# XDcobra/OXR-1.0-ONNX

## Resumen

OXR-1.0-ONNX es una exportación a ONNX Runtime en cuantización int8 del modelo de documentos SoMarkAI/OXR-1.0, creada por XDcobra. El modelo combina detección de layout de página (D-FINE) con un encoder visual SigLIP2 y un decodificador de texto basado en Qwen3-0.6B para localizar los bloques de una página y leer cada uno de ellos: texto, tablas en HTML, fórmulas en LaTeX, código y estructuras químicas en SMILES.

El pack está pensado para ejecutarse en la CPU de teléfonos y ordenadores, y para la familia `oxr` de react-native-sherpa-onnx. El repositorio ocupa 1,5 GB (frente a los 3,1 GB del modelo original), con el decodificador y el encoder visual en 8 bits y el head visual en 4 bits. Soporta 24 idiomas en las pruebas del autor, con chino e inglés como idiomas principales. Es relevante porque permite desplegar OCR de documentos con estructura compleja (tablas, fórmulas, layout) en dispositivos sin GPU dedicada, con una fidelidad del 95 % en regiones de texto idéntico respecto al modelo original en float32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: D-FINE (layout) + SigLIP2 (vision encoder) + Qwen3-0.6B (decoder de texto) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (layout en float; vision encoder y decoder en 8 bits; visual head en 4 bits con embeddings de palabra en 8 bits) |
| Idiomas soportados | 24 idiomas probados por el autor; principales: chino e inglés |
| Licencia | oxr-open-source-license (Apache 2.0 con términos adicionales) |
| Formato de pesos | ONNX (MatMulNBits, bloques de 32, simétrico); requiere ONNX Runtime con operadores contrib |

## Arquitectura y entrenamiento

El pack consta de cinco componentes ONNX más el tokenizador y un manifiesto (`ocr_manifest.json` con tamaños de imagen, clases del layout y tokens de fin). `layout.onnx` (D-FINE, 79 MB, float) detecta los bloques de la página; `vision_encoder.onnx` (SigLIP2, 474 MB, 8 bits) convierte parches de imagen en features; `visual_head.onnx` (265 MB, 4 bits en pesos, 8 bits en embeddings de palabra) transforma features en tokens de imagen; `embedding.onnx` gestiona los tokens de texto y los marcadores de imagen; y `decoder.onnx` (Qwen3-0.6B, 688 MB, 8 bits, caché en un búfer por capa) genera el texto. Los pesos usan `MatMulNBits` con bloques de 32 y cuantización simétrica.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, porque el modelo base es SoMarkAI/OXR-1.0 y esta exportación no detalla esos datos. La innovación destacable es la elección deliberada de 8 bits para el decodificador: frente a un decodificador de 4 bits (220 MB menos), mantiene 93,8 % de texto idéntico frente al 79,8 %, y 99,9 % de celdas de tabla idénticas frente al 91,7 %.

## Capacidades

- Detección de bloques de página con 12 tipos: `title`, `text`, `table`, `formula`, `picture`, `caption`, `code`, `footnote`, `pageHeader`, `pageFooter`, `stamp` y `chemicalStructure`.
- OCR de texto impreso y manuscrito (error de carácter medio del 7,0 % en manuscrito frente a la verdad escrita).
- Extracción de tablas a HTML (68 de 72 tablas con todas las celdas idénticas).
- Reconocimiento de fórmulas a LaTeX (99 %, 93 de 94).
- Reconocimiento de código y de estructuras químicas a SMILES.
- Salida en orden de lectura.
- Modo solo-layout (`onnx/layout`) para obtener únicamente las coordenadas y tipos de bloque, con `readKinds: []` en react-native-sherpa-onnx.
- Multilingüe: 24 idiomas en pruebas; lectura correcta en scripts latinos impresos; falla en árabe, hebreo y tailandés igual que el modelo original.
- Ejecución en CPU (teléfonos y ordenadores) mediante ONNX Runtime.

## Casos de uso

- Digitalización de documentos en móvil sin conexión: la arquitectura CPU-first y el pack de 1,5 GB permiten ejecutar el OCR localmente en un teléfono con react-native-sherpa-onnx, sin enviar páginas a servidores.
- Extracción de tablas de facturas y estados de cuenta: el modelo detecta los bloques de tabla y emite HTML con un 99,9 % de celdas idénticas al original en pruebas, utilizable para ETL en back-office.
- Conversión de apuntes y artículos científicos a Markdown/LaTeX: identifica fórmulas y código con 99 % de acierto en fórmulas, adecuado para pipelines de curación de documentación técnica.
- Recorte de páginas para otra etapa: usar solo `onnx/layout` (79 MB) para localizar tablas, fórmulas o imágenes y pasar solo el fragmento relevante a otro modelo, reduciendo coste computacional.
- Chequeo de calidad en escaneos densos: el layout con 453 de 453 bloques correctos permite segmentar en producción y alertar de tablas numéricas largas donde la precisión baja.
- Reconocimiento de estructuras químicas: la clase `chemicalStructure` y la salida SMILES permiten extraer moléculas de patentes y fichas técnicas para bases de datos químicas.
- Accesibilidad en lectura de documentos: obtener bloques en orden de lectura y su tipo (títulos, pies, notas al pie) facilita generar versiones estructuradas para lectores de pantalla.

## Benchmarks y rendimiento

Resultados del pack frente al modelo PyTorch original en float32 (greedy), sobre 490 regiones de 30 páginas en 24 idiomas:

| Prueba | Resultado |
|---|---|
| Regiones con el mismo texto | 95 % (460 de 484) |
| Error de carácter, media / mediana | 0,4 % / 0 % |
| Tablas con todas las celdas iguales | 68 de 72 |
| Celdas en la misma posición (media de 72 tablas) | 98,8 % |
| Fórmulas iguales | 99 % (93 de 94) |
| Repeticiones sin fin nuevas / texto perdido | 0 / 0 |
| Manuscrito, error contra la verdad escrita | 7,0 % (original: 6,9 %) |
| Páginas: bloques encontrados como el pipeline oficial | 453 de 453 |
| Páginas: bloques con el mismo texto | 97 % |

Comparativa 8 bits frente a 4 bits en el decodificador (257 regiones idénticas):

| Decodificador | Pack | Mismo texto | Mismas celdas de tabla | Mismas fórmulas |
|---|---:|---:|---:|---:|
| 8 bits (este pack) | 1,52 GB | 93,8 % | 99,9 % | 97,6 % |
| 4 bits, matriz de salida 8 bits | 1,30 GB | 79,8 % | 91,7 % | 90,5 % |

## Requisitos de hardware

- Ejecución en CPU (ARM y x86) mediante ONNX Runtime con operadores contrib; el pack está diseñado explícitamente para CPU de teléfonos y ordenadores.
- Tamaño en disco/RAM: 1,52 GB para el pack completo; 79 MB para el modo solo-layout.
- No requiere GPU; no se especifican VRAM ni requisitos de GPU en la información disponible.
- Despliegue: ONNX Runtime; integración con react-native-sherpa-onnx (familia `oxr`) en React Native.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Pack | Decoder | Licencia | Disponibilidad |
|---|---:|---|---|---|
| XDcobra/OXR-1.0-ONNX (int8) | 1,52 GB | Qwen3-0.6B 8 bits | oxr-open-source-license | Hugging Face, ONNX |
| SoMarkAI/OXR-1.0 (original) | 3,15 GB | float32 | licencia original SoMark | Hugging Face, PyTorch |
| XDcobra/OXR-1.0-ONNX (decoder 4 bits, no publicado) | 1,30 GB | Qwen3-0.6B 4 bits | oxr-open-source-license | no publicado |
| Modo solo-layout (`onnx/layout`) | 79 MB | sin decoder | oxr-open-source-license | incluido en el repo |

No se dispone de comparativas con otros modelos OCR de documentos en la información proporcionada.

## Limitaciones y advertencias

- Tablas numéricas largas y densas pierden precisión: en una de 68 filas el original lee 41 números correctos y este pack 17; en otra, con dos tablas lado a lado, números de diez filas aparecen desplazados una fila. Verificar siempre los números en tablas densas.
- Idiomas: el modelo original está entrenado principalmente en chino e inglés; árabe, hebreo y tailandés fallan de forma sistemática.
- Manuscrito: error de carácter del 7,0 %, superior al de texto impreso.
- Riesgo de alucinación y repeticiones: el pack no introduce repeticiones nuevas, pero el modelo original repite sin token de fin en 6 de las 484 regiones evaluadas.
- Licencia: OXR Open Source License exige licencia comercial a SoMark si la empresa y afiliadas superan 2 millones de USD de financiación o ingresos anuales; obliga a mostrar "Powered by SoMark OXR" con enlace al repositorio en productos que lo usen; y a distribuir `LICENSE`, `LICENSE-APACHE` y `NOTICE`.
- Es una versión modificada no oficial de SoMark; los archivos `.onnx` deben permanecer junto a sus `.onnx_data`, y `embedding.onnx` lee la matriz de salida de `decoder.onnx_data`.
- Requiere ONNX Runtime con operadores contrib (MatMulNBits); sin ellos no carga.

## Enlaces

- Hugging Face: https://huggingface.co/XDcobra/OXR-1.0-ONNX
- Modelo base: https://huggingface.co/SoMarkAI/OXR-1.0
- Repositorio OXR: https://github.com/SoMarkAI/OXR
- Librería de despliegue: https://github.com/XDcobra/react-native-sherpa-onnx
