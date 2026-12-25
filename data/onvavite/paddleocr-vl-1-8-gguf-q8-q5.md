# onvavite/PaddleOCR-VL-1.8-GGUF-Q8-Q5

## Resumen
PaddleOCR-VL-1.8 GGUF Q8_0 y Q5_K_M es una cuantización comunitaria del modelo de reconocimiento óptico de caracteres y comprensión de documentos PaddleOCR-VL-1.8, desarrollado originalmente por PaddlePaddle. El repositorio lo publica el usuario onvavite y no constituye una release oficial de PaddlePaddle. El modelo resuelve el problema de extracción de texto y comprensión de maquetación en imágenes de documentos, con un enfoque multimodal que combina un decodificador y un proyector visual.

Se ha generado localmente con llama-quantize a partir de la release oficial en BF16 GGUF publicada por PaddlePaddle, lo que permite ejecutarlo en llama.cpp sin dependencias propietarias. Es relevante porque reduce el peso a 498 MB (Q8_0) o 341 MB (Q5_K_M) para el decodificador, más un proyector visual de 597 MB, con un conteo total de parámetros de pesos de 466.654.208. El checkpoint base se apoya en una arquitectura OCR multimodal con soporte para inglés, francés y chino.

Existe una brecha importante en la documentación pública: este repositorio no publica pipeline ni resultados de benchmarks más allá de una evaluación interna del autor sobre recortes de manga. No obstante, la licencia Apache-2.0 mantiene la misma permisividad que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo OCR multimodal con decodificador y proyector visual `mmproj`; requiere llama.cpp b8110+ con soporte PaddleOCR-VL) |
| Parametros totales | 466.654.208 |
| Parametros activos | No aplica (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (decodificador), Q5_K_M (decodificador), Q8_0 (proyector `mmproj`) |
| Idiomas soportados | En, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (decodificador Q8_0 / Q5_K_M y `mmproj-Q8_0.gguf`), generado con `llama-quantize` de llama.cpp |

### Detalle de ficheros publicados

| Fichero | Tamano (bytes) |
|---|---:|
| PaddleOCR-VL-1.8-Q8_0.gguf | 498.318.880 |
| mmproj-Q8_0.gguf | 597.575.680 |
| PaddleOCR-VL-1.8-Q5_K_M.gguf | 341.476.896 |

El `mmproj-Q8_0.gguf` hace de proyector visual y se combina con cualquiera de los dos decodificadores. Q8_0 es el recomendado; Q5_K_M es la alternativa más ligera. El repositorio completo ocupa 1,4 GB.

## Arquitectura y entrenamiento
No se ha publicado en la información disponible la arquitectura interna del modelo base (número de capas, tipo de atención, dimensionalidad del proyector visual ni función de pérdida). Lo que consta es que el modelo se distribuye como un decodificador GGUF y un proyector visual GGUF (`mmproj`), lo que implica un esquema multimodal de dos componentes típico de los modelos VLM empaquetados para llama.cpp. El uso requiere `llama-mtmd-cli` con la bandera `--jinja` para activar la plantilla de chat, y una build de llama.cpp b8110 o superior con soporte PaddleOCR-VL ya fusionada.

En cuanto al entrenamiento, la información disponible sólo refleja que la cuantización se realizó el 2026-12-24 con `llama-quantize` desde la revisión `160d75ae` del repositorio oficial `PaddlePaddle/PaddleOCR-VL-1.8-GGUF`, sin intervención de builds de terceros. No constan detalles sobre el dataset de entrenamiento original, número de tokens, composición ni si hubo etapas de RLHF, DPO o ajuste por instrucciones. La cuantización comunitaria no altera los pesos originales más allá de la reducción de precisión, y conserva las notas de atribución y licencia del modelo base.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas y recortes de documentos.
- Comprensión de maquetación de documentos: burbujas de diálogo, paneles de estado y regiones vacías identificadas como tales en la evaluación del autor.
- Procesamiento multimodal: la imagen se codifica mediante `mmproj-Q8_0.gguf` y se consume junto al prompt de texto (`-p "OCR:"`).
- Idiomas: inglés, francés y chino.
- Ejecución íntegra en llama.cpp con `llama-mtmd-cli`, lo que permite despliegue local o en agregadores compatibles con GGUF (`endpoints_compatible`).
- No consta soporte documentado de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni visión genérica fuera del ámbito OCR.
- Plantilla de chat disponible si se activa `--jinja`. El tag `conversational` está presente en los metadatos del Hub, pero no se describe un protocolo conversacional concreto.

## Casos de uso
- Digitalización de manga y cómics: el autor evaluó el modelo sobre 44 recortes estratificados de manga (burbujas, paneles de estado, onomatopeyas y zonas vacías) con Q8_0, obteniendo 87,5 % de acierto exacto en burbujas de diálogo frente a 37,5 % de RapidOCR. Es un caso realista para pipelines de traducción o archivado de cómics donde se prioriza precisión sobre velocidad.
- Segunda pasada de alta precisión en OCR: dado que el modelo tarda unos 17,7 s por recorte en CPU local, encaja como verificador de recortes difíciles tras un primer pase rápido con un OCR ligero (por ejemplo, RapidOCR, 1,78 s por recorte en el mismo entorno).
- Extracción de texto en documentos concurridos: útil cuando las regiones críticas son paneles de estado, cabeceras o tablas pequeñas, ya que el modelo identificó 100 % de acierto exacto en paneles de estado en la evaluación del autor.
- Traducción asistida de documentos en inglés, francés o chino: el OCR alimenta un pipeline de traducción donde el reconocimiento robusto reduce errores aguas abajo. Los tres idiomas declarados cubren casos mixtos frecuentes en documentación técnica y publicaciones asiáticas.
- Procesamiento en entornos con GPU y alto throughput: con el decodificador Q8_0 de ~498 MB y el proyector de ~598 MB, el modelo cabe en GPUs de consumo y puede servir lotes de páginas en pipelines offline de archivística.
- Despliegue de bajo presupuesto en CPU con Q5_K_M: la variante ligera de ~341 MB permite OCR razonable en máquinas sin GPU cuando se acepta una menor precisión y latencia de decenas de segundos por recorte.
- Integración en servicios compatibles con endpoints GGUF: los tags `endpoints_compatible` y el formato GGUF posibilitan servir el modelo desde plataformas agregadoras de modelos locales, útil para prototipos de lectura documental en entornos aislados.

## Benchmarks y rendimiento
El único benchmark publicado en la información disponible es una evaluación del autor sobre 44 recortes estratificados de manga, con el decodificador Q8_0 y comparando contra RapidOCR sobre los mismos recortes:

| Metrica | PaddleOCR-VL-1.8 Q8_0 | RapidOCR |
|---|---:|---:|
| Tasa de error de caracteres (CER) | 0,0442 | 0,1086 |
| Tasa de error de palabras (WER) | 0,0733 | 0,2733 |
| Texto normalizado exacto | 77,3 % | 56,8 % |
| Burbujas de diálogo exactas | 87,5 % | 37,5 % |
| Paneles de estado exactos | 100 % | 100 % |
| Regiones vacías (falsos positivos) | 0 sobre 6 | No disponible |
| Velocidad por recorte en CPU | ~17,7 s | ~1,78 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio suma 1,4 GB en disco; el decodificador Q8_0 pesa ~498 MB y el proyector visual ~598 MB, por lo que la inferencia completa cabe holgadamente por debajo de 4 GB de VRAM en el caso Q8_0 y por debajo de 3 GB con Q5_K_M, aunque la información disponible no detalla el pico de memoria de activaciones.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con ≥6 GB de VRAM podría alojar el modelo; modelos tipo A100, H100 o RTX 4090 son sobredimensionados para el modelo, pero pueden usarse para batch o servicio concurrente.
- GPU de consumo: por los tamaños indicados, el modelo cabe en tarjetas de gama media y entrada con 4 GB o más, aunque no hay un listado oficial de compatibilidades.
- Opciones de despliegue: `llama-mtmd-cli` de llama.cpp, que requiere build b8110 o superior con soporte PaddleOCR-VL y `--jinja` para la plantilla de chat. Complementa el `mmproj-Q8_0.gguf`. No constan instrucciones para vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput: el autor mide ~17,7 s por recorte en CPU local con Q8_0; no se publican cifras en GPU ni throughput de lote.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 Q8_0 (este repo) | 466,7 M, ~498 MB dec. + ~598 MB mmproj | No disponible | En, fr, zh | Apache-2.0 | Disponible, cuantización comunitaria |
| PaddleOCR-VL-1.8 (base oficial) | No disponible (misma arquitectura, BF16 GGUF) | No disponible | En, fr, zh | Apache-2.0 | Disponible, release oficial PaddlePaddle (`160d75ae`) |
| RapidOCR | No disponible | No disponible | No disponible | No disponible | Usado como referencia en el benchmark del autor |

En la información disponible no hay comparativas frente a otros VLM de OCR como Donut, TrOCR o Nougat. La única referencia directa es RapidOCR, con CER 0,0442 frente a 0,1086 y 17,7 s frente a 1,78 s por recorte en CPU.

## Limitaciones y advertencias
- El repositorio no es oficial de PaddlePaddle: los pesos fueron cuantizados por un tercero (onvavite) y no pasan por garantía de la entidad original.
- La evaluación del benchmark es reducida: 44 recortes de manga, lo que limita la extrapolación a otros dominios (facturas, formularios, documentos escaneados).
- La latencia en CPU es significativamente alta (~17,7 s por recorte con Q8_0), lo que penaliza su uso en tiempo real sin GPU.
- No hay documentación sobre sesgos ni sobre el comportamiento del modelo con sesgos conocidos del dataset original.
- Riesgo de alucinación: no se ha caracterizado; en OCR, un modelo generativo puede introducir caracteres no presentes en la imagen. Solo se reporta 0 falsos positivos en 6 recortes vacíos, muestra pequeña.
- Idiomas limitados a inglés, francés y chino; no se declara soporte de castellano, alemán ni otros.
- Sin datos sobre longitud de contexto, por lo que no se conocen límites para documentos largos ni estrategias de troceado.
- Licencia Apache-2.0 permite uso comercial, pero al ser cuantización comunitaria conviene verificar la consistencia con los avisos originales al redistribuir.
- El uso requiere llama.cpp b8110 o superior con soporte PaddleOCR-VL y `--jinja`; builds antiguas no funcionarán.
- No se documentan opciones de despliegue en servidores de alta concurrencia (vLLM, TGI), lo que limita su uso en producción gestionada sin trabajo adicional.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/onvavite/PaddleOCR-VL-1.8-GGUF-Q8-Q5
- Modelo base oficial: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8-GGUF
- llama.cpp (referencia del runtime y de `llama-quantize`): https://github.com/ggml-org/llama.cpp
- Repositorio PaddlePaddle (organización autora del modelo base): https://github.com/PaddlePaddle
