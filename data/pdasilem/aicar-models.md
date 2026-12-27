# pdasilem/aicar-models

## Resumen

`pdasilem/aicar-models` es un repositorio de pesos ONNX en FP16 destinados a la aplicación AICAR Desktop, cuyo propósito es la separación de voces en pistas de música (eliminación de voz para obtener acompañamiento instrumental o extracción de la pista vocal). No es un modelo de lenguaje, sino un par de modelos de separación de fuentes de audio derivados de dos redes de Ultimate Vocal Remover (UVR): UVR-MDX-NET Voc FT y 6_HP-Karaoke-UVR.

Los pesos originales se han modificado para operar con una ventana fija más corta y se han convertido a FP16 sin reentrenamiento adicional. El repositorio ocupa aproximadamente 0,1 GB e incluye el hash SHA-256 de cada archivo para verificación de integridad. La relevancia de la publicación radica en que empaqueta en un formato portable (ONNX) modelos de separación vocal de alta calidad para su ejecución local en escritorio, evitando dependencias de los entornos Python completos de UVR.

No se declara licencia para los pesos, ni idiomas, ni pipeline estándar de Hugging Face, lo que limita su uso directo en producción sin aclarar antes los términos de redistribución de los modelos fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de separación de fuentes de audio (derivada de UVR-MDX-NET y 6_HP-Karaoke-UVR); arquitectura interna detallada no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio); ventana fija más corta que los originales, valor concreto no disponible |
| Tipos de cuantizacion | FP16 (conversión desde los pesos originales) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | No disponible (el autor no declara licencia para los pesos) |
| Formato de pesos | ONNX (FP16) |

Archivos incluidos:

| Archivo | Modelo fuente | SHA-256 |
|---|---|---|
| `mdx-voc-ft-t64-fp16.onnx` | UVR-MDX-NET Voc FT | `615f8341f34aafab7e70336141a7f2503ee8cc508a99a77eed71d4a5a9ab9e72` |
| `hp6-t160-fp16.onnx` | 6_HP-Karaoke-UVR | `cb461b044777bb02bc496ef95091781b66c104ccbe73d62855192abc18dab282` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de los modelos más allá de su origen: `mdx-voc-ft-t64-fp16.onnx` deriva de UVR-MDX-NET Voc FT y `hp6-t160-fp16.onnx` de 6_HP-Karaoke-UVR, ambos procedentes del proyecto Ultimate Vocal Remover. El autor indica que los pesos se modificaron para usar una ventana fija más corta y se convirtieron a FP16, sin reentrenamiento. No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens ni procesos de ajuste como RLHF o DPO (no aplicables directa­mente a este tipo de modelo).

El sufijo `t64` y `t160` en los nombres de archivo sugiere configuraciones de tamaño de ventana o número de frames, pero el autor no explicita su significado ni las implicaciones de la ventana reducida frente a los modelos originales.

## Capacidades

- Separación de voz y acompañamiento en pistas de música (eliminación vocal / karaoke).
- Inferencia en formato ONNX, ejecutable con runtimes ONNX estándar (ONNX Runtime, etc.).
- Pesos en FP16, lo que reduce el tamaño y permite ejecución en CPU o GPU con menor huella de memoria.
- Dos variantes: una orientada a separación vocal general (UVR-MDX-NET Voc FT) y otra orientada a karaoke (6_HP-Karaoke-UVR).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües de texto.
- Mirroring en aplicaciones: pensado para uso dentro de AICAR Desktop.

## Casos de uso

- Aplicaciones de karaoke: el modelo `hp6-t160-fp16.onnx` permite eliminar la voz de una canción para obtener la pista instrumental reproducible en un reproductor de karaoke.
- Extracción de pistas vocales para producción musical: los usuarios pueden aislar la voz para remezclas, edición o corrección, usando `mdx-voc-ft-t64-fp16.onnx` como separador principal.
- Ejecución local en escritorio: al distribuir pesos ONNX autocontenidos, la aplicación AICAR Desktop puede procesar audio sin depender de un entorno Python completo ni de servicios en la nube.
- Definición de infraestructura linux/macOS: los modelos ONNX son portables entre sistemas operativos y se ejecutan con ONNX Runtime, lo que simplifica el empaquetado multiplataforma.
- Documentación/pruebas de integración: los hashes SHA-256 permiten verificar la integridad de los pesos en pipelines de distribución o instaladores.
- Educación y prototipado: sirve como ejemplo de conversión de modelos UVR a ONNX FP16 con ventana fija para quienes desarrollen aplicaciones de separación de fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio pesa 0,1 GB para ambos modelos en FP16, por lo que la huella de memoria será relativamente baja, pero no se especifica).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (~0,1 GB) y la cuantización FP16, pero el fabricante no lo confirma.
- Opciones de despliegue: ONNX Runtime (CPU/GPU) y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible; depende del tamaño de ventana fija, la longitud del audio y el hardware.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pdasilem/aicar-models | ONNX FP16 | ~0,1 GB total | Ventana fija no especificada | No disponible | Hugging Face |
| UVR-MDX-NET (original) | Peso nativo UVR | No disponible | Ventana original más larga | No disponible | Repositorio UVR |
| 6_HP-Karaoke-UVR (original) | Peso nativo UVR | No disponible | Ventana original | No disponible | Repositorio UVR |

Comparativa en rendimiento: no disponible; no se han publicado métricas que permitan comparar calidad de separación (SDR, SIR, SAR) entre estas variantes.

## Limitaciones y advertencias

- Licencia no declarada: el autor indica explícitamente que no se declara licencia para los pesos, lo que impide usar el modelo en producción comercial sin aclarar antes los términos de los modelos fuente (Ultimate Vocal Remover).
- Derivación de modelos de terceros: se han modificado y reconvertido pesos originales, por lo que los términos de uso deberían verificarse también en el proyecto UVR.
- Ventana fija reducida: al acortar la ventana respecto a los modelos originales, la calidad en piezas largas o con estructuras musicales complejas puede diferir; no se documentan mediciones.
- Sin reentrenamiento: los pesos no se han ajustado tras la conversión, por lo que cualquier pérdida de calidad se debería exclusivamente a la ventana fija y a la cuantización FP16.
- Ausencia de benchmarks y de documentación técnica: no hay métricas de separación publicadas ni detalles de arquitectura, lo que complica la evaluación objetiva.
- Riesgo de artefactos de separación: como en todo modelo de separación de fuentes, pueden aparecer restos de voz en el instrumental o música residual en la pista vocal, especialmente con mezclas densas.
- No dispone de pipeline de Hugging Face ni de idiomas declarados; su uso está pensado exclusivamente para la aplicación AICAR Desktop.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pdasilem/aicar-models
- Ultimate Vocal Remover (proyecto fuente): https://github.com/Anjok07/ultimatevocalremovergui
