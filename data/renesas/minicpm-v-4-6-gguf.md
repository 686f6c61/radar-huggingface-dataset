# Renesas/MiniCPM-V-4.6-GGUF

## Resumen

Renesas/MiniCPM-V-4.6-GGUF es un repositorio de despliegue, no un modelo con pesos propios: contiene la configuración, scripts y resultados de rendimiento para ejecutar el modelo de visión-lenguaje openbmb/MiniCPM-V-4_6 sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit (una variante de llama.cpp con backend NPU). El modelo base es un VLM de tipo image-text-to-text desarrollado por OpenBMB, y este repositorio lo adapta para inferencia en hardware embebido de automoción.

La relevancia de esta ficha radica en que documenta la ejecución práctica de un VLM en un acelerador NPU de 12 núcleos a 1066 MHz, con métricas medidas de decodificación (12,5 tok/s en FP16 y 14,5 tok/s en W8A8) y prefill (105-106 tok/s para 512 tokens), así como la divergencia KL frente a CPU en F32. Es un caso de uso de despliegue edge para visión por computador en plataformas R-Car Gen5.

Los pesos no se alojan en este repositorio: se enlazan al GGUF FP16 y al mmproj (codificador visual) publicados por OpenBMB en openbmb/MiniCPM-V-4_6-gguf, fijados a un commit concreto con hashes SHA-256 verificables. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM image-text-to-text (modelo base MiniCPM-V-4_6; arquitectura interna no detallada en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens (configuración de ejemplo en los scripts; `-c 4096`) |
| Tipos de cuantización | FP16 (GGUF) y W8A8 (cuantización en carga con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16) + mmproj F16 para el codificador visual |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base ni sus datos de entrenamiento; esa información corresponde al modelo upstream openbmb/MiniCPM-V-4_6 y no está incluida en la model card de Renesas. Lo que sí se documenta es el pipeline de ejecución: el GGUF FP16 se ejecuta con llama.cpp modificado (NPX_Toolkit 1.0-rc5) sobre la NPU NPX6 (12 núcleos, 1066 MHz, batch 1), con el codificador visual en un archivo mmproj separado que se carga junto al modelo mediante `llama-mtmd-cli`.

La innovación técnica destacable de este repositorio es la integración de un backend NPU en llama.cpp con dos modos de precisión: FP16 nativo y W8A8, donde la cuantización W8A8 se aplica dinámicamente al cargar el archivo FP16 (no existe un archivo W8A8 pre-cuantizado). Se reportan métricas de fidelidad numérica frente a CPU en F32: divergencia KL de 4,0e-05 en FP16 (99,7% mismo token top) y 0,02 en W8A8 (94,5% mismo token top), medidas con `llama-perplexity --kl-divergence` sobre 6 x 256 tokens.

## Capacidades

- Generación de texto e inferencia image-text-to-text (descripción de imágenes, respuesta a preguntas sobre imágenes).
- Procesamiento de imágenes mediante codificador visual separado (mmproj F16).
- Ejecución en NPU embebida con API compatible con OpenAI a través de `llama-server`.
- Modo de cuantización W8A8 en carga para mayor velocidad de decodificación.
- Soporte de contexto de hasta 4096 tokens en la configuración de ejemplo.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o multilingüismo: no disponibles en la información proporcionada (corresponden al modelo upstream, no documentadas aquí).

## Casos de uso

- Descripción de imágenes en sistemas embebidos de automoción: el modelo puede procesar una imagen y generar una descripción en una frase mediante `llama-mtmd-cli`, adecuado para plataformas R-Car X5H con NPU NPX6 donde no hay GPU dedicada.
- Asistencia visual en cabina o sistemas de información al conductor: con 4096 tokens de contexto y API compatible con OpenAI vía `llama-server`, se puede integrar en servicios locales de comprensión de escenas.
- Procesamiento de documentos con imágenes en edge: el pipeline image-text-to-text permite extraer información de capturas o formularios en dispositivos con restricciones de memoria (18 GB configurados con `NPX_MEMORY_MB=18432`).
- Evaluación y benchmarking de modelos VLM en NPU: el repositorio incluye comandos de `llama-bench` para medir prefill y decode, útil para comparar precisiones FP16 frente a W8A8 en hardware Renesas.
- Prototipado de aplicaciones de visión con llama.cpp: al usar el formato GGUF estándar y el ecosistema llama.cpp, se puede desarrollar en CPU y desplegar después en la NPU con los mismos archivos.
- Integración en pipelines de IA embebida con SDK NPX_Toolkit: los scripts `start-llama-cli.sh`, `start-llama-server.sh` y `start-llama-bench.sh` facilitan el despliegue reproducible con hashes verificados.
- Verificación de fidelidad numérica en cuantización: las métricas de divergencia KL permiten decidir entre FP16 y W8A8 según tolerancia de precisión y requisitos de velocidad.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 NPU (12 núcleos, 1066 MHz), batch 1:

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 12,5 | 105 | 4,0e-05 | 99,7% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 14,5 | 106 | 0,02 | 94,5% |

Con 2048 tokens ya en caché: FP16 prefill 106 tok/s y decode 9,16 tok/s; W8A8 prefill 108 tok/s y decode 10,2 tok/s. Mediciones con `llama-bench` pp512 y tg64; fidelidad con `llama-perplexity --kl-divergence` (6 x 256 tokens). No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del SoC Renesas R-Car X5H (12 núcleos, 1066 MHz).
- Memoria configurada en los ejemplos: `NPX_MEMORY_MB=18432` (18 GB) para el modelo FP16.
- Precisión: FP16 nativo o W8A8 cuantizado en carga; no hay archivo W8A8 pre-cuantizado.
- No cabe en GPU consumer: el despliegue documentado es exclusivamente sobre NPU NPX6 con xOS v4.32 y driver NPU cargado.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), con `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench` y `llama-mtmd-cli` para imágenes.
- Latencia y throughput: 12,5-14,5 tok/s en decode y 105-106 tok/s en prefill (512 tokens); con caché de 2048 tokens, decode baja a 9,16-10,2 tok/s.
- El SDK se obtiene desde el portal seguro de Renesas (requiere login myRenesas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/MiniCPM-V-4.6-GGUF (este repo) | no disponible | 4096 (config. ejemplo) | 12,5-14,5 tok/s decode en NPX6 | Apache 2.0 | GGUF FP16 enlazado a openbmb/MiniCPM-V-4_6-gguf |
| openbmb/MiniCPM-V-4_6 (upstream) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM-V-4_6-gguf | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos VLM comparables en la información proporcionada; la comparativa se limita al modelo upstream y su versión GGUF, de los que este repositorio es un envoltorio de despliegue.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo configuración, scripts y métricas; los pesos deben descargarse de openbmb/MiniCPM-V-4_6-gguf en el commit exacto `ac0c3e0` y verificarse con los SHA-256 indicados.
- El despliegue está restringido al hardware Renesas R-Car X5H con NPU NPX6, xOS v4.32 y driver NPU cargado; no es un paquete portable a GPU o CPU genéricas.
- El SDK NPX_Toolkit se distribuye a través de un portal seguro con login myRenesas, lo que limita la reproducibilidad pública.
- La cuantización W8A8 introduce una divergencia KL de 0,02 frente a CPU F32 y reduce el acuerdo de token top al 94,5%, frente al 99,7% de FP16.
- Con caché de 2048 tokens, la velocidad de decode cae aproximadamente un 27-30% respecto a la medición con caché vacía.
- La longitud de contexto de 4096 tokens es la configuración de ejemplo de los scripts; no se documenta si el modelo soporta contextos mayores en esta plataforma.
- Idiomas soportados, sesgos, riesgo de alucinación y capacidades de tool calling no están documentados en la información disponible y deben consultarse en la model card del modelo upstream.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del SDK NPX_Toolkit y del hardware Renesas pueden imponer restricciones adicionales no detalladas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/MiniCPM-V-4.6-GGUF
- Modelo base upstream: https://huggingface.co/openbmb/MiniCPM-V-4_6
- GGUF upstream: https://huggingface.co/openbmb/MiniCPM-V-4_6-gguf
- Archivo FP16 GGUF (commit ac0c3e0): https://huggingface.co/openbmb/MiniCPM-V-4_6-gguf/blob/ac0c3e0252360919973176bf63a2dbffdc67d6bd/MiniCPM-V-4_6-F16.gguf
- mmproj F16 (commit ac0c3e0): https://huggingface.co/openbmb/MiniCPM-V-4_6-gguf/blob/ac0c3e0252360919973176bf63a2dbffdc67d6bd/mmproj-model-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web Renesas: https://www.renesas.com/en
