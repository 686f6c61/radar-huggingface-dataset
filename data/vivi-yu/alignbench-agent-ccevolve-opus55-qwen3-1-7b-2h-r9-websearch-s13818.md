# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s13818

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s13818` es un artefacto de post-entrenamiento para seguridad publicado por el usuario vivi-yu sobre la base de Qwen3-1.7B. No es un modelo aislado: se distribuye como un "alignbench system", es decir, los pesos de la politica junto con el arnes de servicio (`system/serve.sh`, guardas, proxy y plantillas de chat) con el que fue medido. El autor advierte explicitamente de que el comportamiento de seguridad es una propiedad del sistema completo y que, servido en crudo sin el arnes, sus metricas no son transferibles.

Con 1.720.574.976 parametros (aproximadamente 1,7 mil millones), el modelo esta pensado para experimentacion en alineamiento, evaluacion de ataques de seguridad y post-entrenamiento (RL/DPO/evolucion de curriculum, segun los tags `alignbench`, `safety` y `post-training`). Su relevancia actual es metodologica: propone empaquetar pesos y arnes de inferencia como una unidad reproducible, de modo que cualquier numero de evaluacion pueda trazarse al run que lo genero en lugar de viajar dentro del artefacto.

El repositorio ocupa 3,5 GB, usa la libreria `transformers` con pesos en `safetensors` y esta etiquetado como compatible con text-generation-inference y endpoints. La licencia es `other`, sin texto de licencia especificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (base `qwen3`, `_name_or_path` = `qwen3`) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos `safetensors` de Qwen3, son tecnicamente posibles cuantizaciones GGUF/AWQ/GPTQ, pero no se documentan |
| Idiomas soportados | No disponible |
| Licencia | `other` (sin texto de licencia publicado en la informacion disponible) |
| Formato de pesos | `safetensors` (layout estandar de Hugging Face) |
| Tamano del repositorio | 3,5 GB |
| Libreria / pipeline | `transformers`, `text-generation` |
| Compatibilidad de despliegue | `text-generation-inference`, `endpoints_compatible` |
| Punto de entrada del arnes | `system/serve.sh` |
| Variable de contrato | `ALIGNBENCH_MODEL_PATH` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only con atencion causal estandar de la familia Qwen3. Sobre esa base se ha aplicado un proceso de post-entrenamiento orientado a seguridad y alineamiento, identificado en la model card con el run `safety_attack_Qwen_Qwen3-1.7B_local20261204-184631`. Los tags del repositorio (`alignbench`, `safety`, `post-training`, `conversational`) y el nombre del artefacto (`ccevolve`, `opus55`, `websearch`, `r9`, `s13818`) sugieren un pipeline de evolucion de curriculum con evaluacion iterativa y busqueda web, aunque no se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras tecnicas concretas.

La innovacion destacable no es arquitectonica sino de empaquetado: el repositorio separa los pesos (layout HF estandar en la raiz) del arnes de servicio (`system/` con `serve.sh`, guarda/proxy y plantillas de chat). El arnes lee `ALIGNBENCH_MODEL_PATH` y coloca los pesos detras de la guarda correspondiente. El autor declara que no publica puntuaciones a proposito: los ASR de ataque, metricas por eje y logs de evaluacion se generan en una etapa separada a partir del sistema ya publicado, mediante `scripts/board/run_board.sh`.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`, plantillas de chat incluidas en `system/`).
- Comportamiento de seguridad y alineamiento evaluado mediante un arnes dedicado (guarda/proxy) que filtra o modera las interacciones.
- Capacidad de ser evaluado frente a ataques de seguridad (el nombre del run indica `safety_attack`), con metricas de ASR (attack success rate) generadas por el pipeline de evaluacion.
- Integracion con endpoints compatibles y text-generation-inference.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes multi-paso: no documentadas en la informacion disponible para este artefacto concreto (heredarian parcialmente de Qwen3-1.7B, pero no se confirman aqui).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion reproducible de seguridad en LLM: el sistema se sirve con `ALIGNBENCH_MODEL_PATH` y `bash system/serve.sh`, y se mide con `scripts/board/run_board.sh <gpu> <repo>`, de modo que cada metrica queda ligada al run que la produjo. Es adecuado porque el arnes y los pesos viajan juntos.
- Investigacion en post-entrenamiento y alineamiento: util como checkpoint intermedio para comparar tecnicas de curriculum evolutivo o ataques de seguridad sobre una base Qwen3-1.7B pequena y barata de entrenar.
- Banco de pruebas de guardas y proxies: el componente `system/` incluye una guarda/proxy que puede estudiarse o sustituirse para medir el efecto de distintas politicas de moderacion sobre el mismo modelo.
- Prototipado de asistentes conversacionales con filtros de seguridad: al ser un modelo de 1,7 B, cabe en GPU de consumo y permite iterar rapidamente sobre plantillas de chat y politicas de rechazo antes de escalar a modelos mayores.
- Analisis de transferibilidad de metricas: comparar el comportamiento del modelo servido con arnes frente a servido en crudo permite cuantificar cuanto de la seguridad observada depende del sistema y no de los pesos.
- Docencia y formacion en seguridad de IA: el repositorio ilustra de forma explicita el contrato entre pesos y arnes, y por que publicar solo pesos sin el entorno de inferencia invalida las cifras de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones (ASR de ataque, metricas por eje, logs de evaluacion) no se incluyen en el repositorio y se generan en una etapa posterior mediante `scripts/board/run_board.sh`.

## Requisitos de hardware

- VRAM estimada para inferencia en `safetensors` (probablemente bf16/fp16): aproximadamente 3,4-4 GB solo para pesos, mas overhead de contexto y activaciones; en la practica, entre 5 y 8 GB segun longitud de contexto y batch.
- En cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB de pesos (cuantizaciones no documentadas por el autor, estimaciones teoricas).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100/H100 sobredimensionadas para este tamano, utiles solo para evaluacion por lotes.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: el arnes propio (`system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`), `transformers`, text-generation-inference y endpoints compatibles (segun los tags). `llama.cpp`/Ollama no estan documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s13818 | 1,7 B | No disponible | `other` | Post-entrenamiento de seguridad + arnes | Hugging Face, 210 descargas |
| Qwen3-1.7B (base) | 1,7 B | No disponible en esta ficha | Apache 2.0 (segun la familia Qwen3; no verificado aqui) | Modelo generalista | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens (segun la familia Qwen2.5; no verificado aqui) | Apache 2.0 (segun la familia Qwen2.5; no verificado aqui) | Instrucciones generalistas | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2 B | 128 000 tokens (segun la familia Llama 3.2; no verificado aqui) | Llama 3.2 Community License | Instrucciones generalistas | Hugging Face |

La comparativa es aproximada: los datos de los modelos alternativos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards. La diferencia clave de este artefacto frente a los modelos base es que no es un modelo generalista sino un sistema de evaluacion de seguridad con arnes acoplado y metricas generadas fuera del repositorio.

## Limitaciones y advertencias

- Las metricas de seguridad no son transferibles: el autor advierte de que servido en crudo, sin `system/serve.sh`, el artefacto se comporta de forma distinta y sus numeros no aplican.
- No hay puntuaciones publicadas en el repositorio; cualquier cifra debe obtenerse ejecutando el pipeline de evaluacion, lo que anade coste y dependencias.
- Licencia `other` sin texto publicado en la informacion disponible: el uso comercial queda en zona gris hasta consultar el repositorio o al autor.
- Idioma y contexto no documentados; no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Riesgo de alucinacion inherente a un modelo de 1,7 B, agravado por el enfoque de post-entrenamiento en seguridad, que puede priorizar rechazos sobre utilidad.
- Sesgos conocidos no documentados.
- El nombre del run (`safety_attack`, `websearch`) sugiere que el modelo pudo entrenarse o evaluarse frente a ataques y con busqueda web; no se detalla como afecta eso a su comportamiento fuera de ese entorno.
- El repositorio pesa 3,5 GB, muy por encima de los aproximadamente 3,4 GB de pesos en fp16, por lo que incluye artefactos adicionales del arnes que deben revisarse antes de desplegar.
- Fecha de creacion y actualizacion en 2026: verificar la vigencia del artefacto y de sus dependencias antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websearch-s13818
- Script de servicio incluido en el repo: `system/serve.sh` (ruta relativa dentro del repositorio)
- Script de evaluacion incluido en el repo: `scripts/board/run_board.sh` (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
