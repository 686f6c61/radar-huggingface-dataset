# ProtonKicker/glm-ocr-1blk-tq1

## Resumen

`ProtonKicker/glm-ocr-1blk-tq1` es una exportacion en formato GGUF para `llama.cpp` del modelo de vision-lenguaje `zai-org/GLM-OCR`, orientado a reconocimiento optico de caracteres (OCR) y extraccion de informacion estructurada a partir de imagenes de documentos. El repositorio lo mantiene el usuario ProtonKicker y no es un modelo entrenado desde cero, sino una cuantizacion experimental del modelo base de Z.ai (zai-org), con licencia Apache 2.0 heredada del upstream.

La variante principal de este repositorio, `GLM-OCR.1blk.gguf`, aplica una cuantizacion mixta: todos los pesos del decodificador de texto se mantienen en q8_0 salvo un unico bloque (el bloque 8 de 16), que se cuantiza a ternario TQ1_0. El autor lo presenta explicitamente como un experimento de compresion, no como la configuracion recomendada, ya que la familia de modelos degrada hacia bucles o estructuras corruptas cuando mas de un bloque se lleva a TQ1_0.

El interes practico del repo reside en que proporciona, junto al modelo, el fichero de overrides por tensor (`tensor_types_1blk.txt`), la configuracion exacta de `llama-server`, y dos conjuntos de benchmarks (OCRBench subset de 80 imagenes y FUNSD+SROIE de 45 documentos escaneados) que comparan todas las variantes GGUF frente a un export BF16 pristino. Los metadatos del Hub indican 673.285.632 parametros totales y un tamano de repo de 2,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (GLM-OCR, familia glm4 en llama.cpp); encoder de vision + proyector + decoder de texto de 16 bloques |
| Parametros totales | 673.285.632 (metadatos del Hub, pesos completos) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la configuracion de ejemplo usa `--image-max-tokens 4096`) |
| Tipos de cuantizacion | q8_0 (encoder vision y proyector), q4_k_m, q8_0 completo y mixta con 1 bloque en TQ1_0 (ternario) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros separados de decoder de texto y `mmproj` de vision |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-OCR` es un modelo multimodal de tipo imagen-a-texto con pipeline `image-text-to-text`. Su despliegue en `llama.cpp` separa la pila en dos componentes: un encoder de vision mas proyector multimodal empaquetado en `GLM-OCR.q8_0-mmproj.gguf` (cuantizado a q8_0) y un decoder de texto de 16 bloques (`glm4.block_count=int:16`) con `nextn_predict_layers=0` en la configuracion de inferencia. La arquitectura del decoder sigue el esquema glm4 que implementa `llama.cpp`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La innovacion tecnica documentada en este repositorio no esta en el entrenamiento, sino en tecnicas de cuantizacion y experimentacion en inferencia:

- **Cuantizacion ternaria selectiva**: byte-copia y re-cuantizacion a nivel de tensor, con override por tensor para llevar unicamente `blk.8` a TQ1_0 y mantener el resto en q8_0.
- **Experimento de looped transformer sin reentrenamiento**: `tie_gguf_blocks.py` sobrescribe los datos de tensores de un bloque origen sobre otros bloques destino conservando los nombres, de modo que `llama.cpp` carga un modelo de 16 bloques en el que varios bloques calculan funciones identicas (equivalente a repetir un bloque N veces). El autor lo plantea como un test barato de "pensamiento en tiempo de test" aplicado a OCR, aunque los resultados completos de ese experimento no estan resumidos en la informacion disponible.

## Capacidades

- Reconocimiento de texto en imagenes de documentos: texto regular, texto artistico, cadenas de digitos, texto no semantico e texto irregular.
- Reconocimiento de escritura manuscrita (`Handwriting Recognition`, char accuracy 0,955 en BF16) y de expresiones matematicas manuscritas (0,563 en BF16, tarea claramente mas dificil).
- Extraccion de informacion clave (Key Information Extraction) sobre formularios y recibos, con char accuracy de 0,748 en BF16.
- Procesamiento de documentos escaneados reales con ruido y paginas largas, evaluado en FUNSD y SROIE.
- Interfaz conversacional compatible con la API OpenAI de `llama-server` (`/v1/chat/completions`) aceptando `image_url` como data URL o URL HTTP.
- Soporte en `llama-mtmd-cli` para inferencia local por linea de comandos.
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- **Digitalizacion de archivo administrativo**: el modelo puede procesar paginas escaneadas de formularios (FUNSD) y devolver el texto en orden de lectura, util para pipelines de recuperacion documental donde el OCR clasico falla con layout complejo.
- **Extraccion de campos de facturas y recibos**: SROIE evalua exactamente la concatenacion de valores de campos (empresa, direccion, fecha, total) sobre 24 recibos reales; el modelo obtiene un word recall de 0,981 en BF16, lo que lo hace viable para extraccion asistida con revision humana posterior.
- **Lectura de manuscritos en entornos de bajo recurso**: con ~866 MiB en q4_k_m + mmproj q8_0, puede desplegarse en portatiles o mini-PC para digitalizar notas manuscritas sin enviar datos a la nube.
- **Reconocimiento de expresiones matematicas manuscritas**: util en herramientas de conversion de apuntes a LaTeX, aunque la metrica de esta tarea (0,561 en q4_k_m) exige validacion humana o un segundo paso de correccion.
- **Servicio OCR self-hosted con API OpenAI-compatible**: mediante `llama-server` con `-ngl 99 -fa 1` y `--image-max-tokens 4096`, se expone como endpoint HTTP sustituible por servicios OCR comerciales en arquitecturas ya basadas en el SDK de OpenAI.
- **Experimentacion en cuantizacion de modelos multimodales**: el repositorio incluye el override por tensor y los scripts de benchmark, por lo que sirve como banco de pruebas reproducible para estudiar el impacto de cuantizaciones ternarias en tareas estructuradas.
- **Investigacion sobre looped transformers aplicados a OCR**: el experimento de weight tying permite probar hipotesis de refinamiento iterativo sin coste de entrenamiento.

## Benchmarks y rendimiento

Subconjunto estratificado de OCRBench (80 imagenes), exactitud de caracteres por tarea:

| Tarea | BF16 | q8full | q4_k_m | 1blk_tq1 |
|---|---:|---:|---:|---:|
| Artistic Text Recognition | 0,989 | 0,989 | 0,989 | 0,989 |
| Digit String Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| Handwriting Recognition | 0,955 | 0,955 | 0,955 | 0,930 |
| Handwritten Mathematical Expression Recognition | 0,563 | 0,563 | 0,561 | 0,468 |
| Irregular Text Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| Key Information Extraction | 0,748 | 0,748 | 0,769 | 0,232 |
| Non-Semantic Text Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| Regular Text Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| **Media (todas las tareas)** | **0,907** | **0,907** | **0,909** | **0,827** |

FUNSD + SROIE (45 documentos escaneados reales):

| Dataset | Metrica | BF16 | q8full | q4_k_m | 1blk_tq1 |
|---|---|---:|---:|---:|---:|
| FUNSD | char_acc | 0,637 | 0,637 | 0,629 | 0,539 |
| FUNSD | word_recall | 0,851 | 0,847 | 0,862 | 0,802 |
| SROIE | char_acc | 0,146 | 0,146 | 0,146 | 0,154 |
| SROIE | word_recall | 0,981 | 0,981 | 0,981 | 0,892 |

Conclusiones del autor: `q8full` empata con BF16 en el subconjunto OCRBench; `q4_k_m` iguala o supera ligeramente a BF16 de media; `1blk_tq1` degrada significativamente en tareas estructuradas, en especial en Key Information Extraction (0,232 frente a 0,769). No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (decoder + mmproj, cifras del autor): ~866 MiB con `q4_k_m` + `q8_0-mmproj`, ~1148 MiB con `q8full` + `q8_0-mmproj`, ~1123 MiB con `1blk_tq1` + `q8_0-mmproj`.
- Con esos tamanos, el modelo cabe con holgura en cualquier GPU de consumo actual (RTX 3060 12 GB, RTX 4070, RTX 4090) e incluso en GPUs de 4-6 GB, dejando margen para el cache KV y los tokens de imagen.
- Tamano de repo en el Hub: 2,3 GB (incluye todas las variantes GGUF y los ficheros de benchmark).
- Despliegue soportado: `llama-server` (API OpenAI-compatible) y `llama-mtmd-cli`. No hay informacion de soporte en vLLM, Ollama ni TGI.
- Opciones de inferencia recomendadas por el autor: `-ngl 99 -fa 1` (todos los layers en GPU con flash attention) y `--image-max-tokens 4096`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para CPU-only: no se documenta, aunque el formato GGUF y los ~866 MiB del build q4_k_m lo hacen tecnicamente viable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtonKicker/glm-ocr-1blk-tq1 | ~673 M | No disponible | OCR multimodal cuantizado (experimento ternario) | Apache 2.0 | GGUF en Hugging Face |
| zai-org/GLM-OCR (base) | ~673 M (metadatos del Hub) | No disponible | OCR multimodal sin cuantizar | Apache 2.0 | Modelo base en Hugging Face |
| Variantes GGUF del mismo repo (q4_k_m, q8full) | ~673 M | No disponible | OCR multimodal cuantizado estandar | Apache 2.0 | GGUF en Hugging Face |

No hay informacion disponible sobre otros modelos de OCR comparables (por ejemplo de la familia PaddleOCR, Donut o Qwen-VL) en la documentacion proporcionada.

## Limitaciones y advertencias

- La variante `1blk_tq1` degrada de forma severa en extraccion de informacion clave (0,232 frente a 0,769 en BF16) y en expresiones matematicas manuscritas (0,468 frente a 0,563); no es recomendable para produccion.
- El propio autor indica que la familia de modelos colapsa en bucles o estructura degradada cuando mas de un bloque del decoder se lleva a TQ1_0, lo que limita la exploracion de cuantizaciones ternarias mas agresivas.
- El char accuracy en SROIE es de solo 0,146 en todas las variantes: la metrica de caracteres sobre ese GT es practicamente inutil como senal de calidad, aunque el word recall (0,981) sea alto. Conviene validar con metricas de campo, no de caracter.
- Requiere overrides explicitos en la linea de comandos (`--override-kv glm4.block_count=int:16,glm4.nextn_predict_layers=int:0`); sin ellos el modelo puede no cargar correctamente en `llama.cpp`.
- Riesgo de alucinacion en OCR no cuantificado en la informacion disponible; los benchmarks miden exactitud de caracteres y recall de palabras, no fidelidad semantica.
- Idiomas soportados no disponibles: no hay evidencia en la informacion de cobertura multilingue.
- La licencia Apache 2.0 es permisiva para uso comercial, pero este repositorio es un derivado de cuantizacion y no constituye una auditoria legal del modelo base `zai-org/GLM-OCR`.
- El benchmark OCRBench usa solo 80 imagenes y FUNSD+SROIE 45 documentos; los tamanos de muestra son pequenos para conclusiones estadisticamente robustas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-1blk-tq1
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Dataset OCRBench citado: https://huggingface.co/datasets/echo840/OCRBench
- Ficheros de benchmark: `benchmarks/ocrbench_80_summary.json` y `benchmarks/funsd_sroie_45_summary.json` dentro del repositorio
- Override por tensor: `tensor_types_1blk.txt` dentro del repositorio
- Script de weight tying citado en la model card: `tie_gguf_blocks.py` (no se proporciona URL independiente)
