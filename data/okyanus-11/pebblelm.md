# okyanus-11/PebbleLM

## Resumen

PebbleLM (nombre de aplicación "Pebble 1.0") es un paquete de distribución de cuantizaciones GGUF del modelo Qwen2.5-1.5B-Instruct, mantenido por el usuario Okyanus-11. No se trata de un modelo entrenado ni afinado por el proyecto: el propio autor declara explícitamente que los pesos subyacentes son Qwen2.5-1.5B-Instruct, creado por Alibaba Cloud / el equipo Qwen, y que el archivo por defecto (`pebble1.0.gguf`) es una copia renombrada de una cuantización Q4_K_S de terceros (bartowski).

El valor del repositorio está en la experiencia de uso local: ofrece seis variantes GGUF intercambiables (de Q3_K_M a Q8_0) de los mismos pesos, checksums SHA-256 publicados, configuración de Ollama con perfiles de sistema/plantilla/parámetros y un runtime pensado para CPU (llama.cpp vía `llama-cpp-python`, con capas GPU desactivadas por defecto). Con 1.543.714.304 parámetros y formato conversacional ChatML, cubre el nicho de inferencia offline en equipos sin GPU dedicada.

Es relevante ahora como ejemplo de empaquetado reproducible de un modelo pequeño de 1,5B para entornos sin conexión, y como recordatorio de buenas prácticas de procedencia: renombrar un checkpoint no altera su autoría, su licencia (Apache-2.0) ni su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (según modelo base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q3_K_M, Q4_K_S (por defecto), Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Runtime recomendado | llama.cpp / llama-cpp-python (CPU), Ollama |
| Tamano del archivo por defecto | ~940 MB (Q4_K_S) |
| Metodo de cuantizacion | imatrix |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen2.5-1.5B-Instruct: un transformer de la familia Qwen2 con 1.543.714.304 parámetros. PebbleLM no añade capas, atención lineal, decodificación especulativa ni modificaciones de arquitectura: el repositorio distribuye los mismos pesos en seis formatos GGUF.

En cuanto al entrenamiento, no hay información en la model card sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO aplicados por Okyanus-11, porque este proyecto no ha entrenado ni afinado ningún modelo. Las cinco variantes adicionales de cuantización se generaron a partir del checkpoint BF16 de Qwen2.5-1.5B-Instruct. El autor documenta SHA-256 para todos los archivos en `quantizations/SHA256SUMS.txt`. La identidad "Pebble" no está aprendida en los pesos: se inyecta mediante un system prompt en tiempo de ejecución, y los perfiles de Ollama (`system`, `template`, `params`) se guardan en `ollama-config/` para evitar fallos conocidos del importador de Ollama (`no Location header`).

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Capacidades heredadas de Qwen2.5-1.5B-Instruct (razonamiento básico, código y matemáticas de nivel de modelo de 1,5B); la model card no detalla evaluaciones propias.
- Inferencia 100 % offline tras la descarga, orientada a CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución mediante llama.cpp / `llama-cpp-python` y Ollama.
- Seis niveles de precisión para ajustar tamaño y calidad según el hardware.
- Tool calling y capacidades de agente: no documentadas en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistente de chat offline en portátiles sin GPU: con el GGUF Q4_K_S (~940 MB) y llama-cpp-python en CPU, se puede mantener un asistente conversacional local sin conexión a Internet, útil en entornos con datos sensibles o sin red.
- Despliegue en dispositivos de borde (edge) con RAM limitada: la variante Q3_K_M reduce el espacio en disco y la memoria frente a Q4_K_S, permitiendo ejecutar el modelo en Raspberry Pi u ordenadores de 4-8 GB de RAM.
- Prototipado rápido de aplicaciones conversacionales: el formato ChatML y la integración directa con Ollama permiten levantar una API de chat local en minutos para validar prompts antes de migrar a un modelo mayor.
- Evaluación de cuantizaciones: los seis archivos GGUF y su fichero `SHA256SUMS.txt` permiten comparar la degradación de calidad entre Q3_K_M y Q8_0 sobre el conjunto de prompts publicado en `okyanus-11/PebbleLM-Eval`.
- Generación de texto en pipelines sin GPU: al soportar llama.cpp, puede integrarse como procesador de resúmenes o clasificaciones textuales en scripts por lotes ejecutados en servidores solo-CPU.
- Distribución reproducible en entornos aislados: los checksums y la doble copia (Hugging Face y GitHub LFS) facilitan la verificación de integridad en instalaciones air-gapped.
- Base para afinar o aplicar system prompts propios: al ser Apache-2.0 y basarse en Qwen2.5-1.5B-Instruct, es un punto de partida ligero para experimentos de ajuste supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval ni GSM8K propias, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 0 GB en GPU; el runtime por defecto de PebbleLM desactiva explícitamente las capas en GPU y ejecuta en CPU.
- RAM estimada en CPU: alrededor de 1 GB para Q4_K_S (~940 MB de archivo) más el overhead del contexto; no se dispone de cifras oficiales para el resto de variantes.
- GPU recomendadas: no aplica para el uso previsto; en caso de forzar capas GPU con llama.cpp, cualquier GPU con ≥ 2-3 GB de VRAM puede alojar el modelo cuantizado, aunque el proyecto no lo documenta.
- Cabida en GPU de consumo: el modelo de 1,5B cuantizado cabe en cualquier GPU de consumo (RTX 3060, 4060, 4090, etc.) si se habilita el offload, pero la configuración distribuida es CPU-only.
- Despliegue: llama.cpp vía llama-cpp-python, Ollama (importación desde Hugging Face con etiqueta de cuantización o perfil local), compatible con endpoints.
- Latencia y throughput: no disponibles; la model card no publica mediciones (solo advierte de que `ollama --verbose` imprime un bloque de estadísticas y no un temporizador de una línea).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| PebbleLM (Qwen2.5-1.5B-Instruct Q4_K_S renombrado) | 1,54B | no disponible | 6 GGUF (Q3_K_M a Q8_0) | Apache-2.0 | Paquete comunitario con perfiles Ollama y checksums |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | no disponible en esta ficha | safetensors (BF16) | Apache-2.0 | Modelo original de Alibaba Cloud; referencia de facto |
| bartowski/Qwen2.5-1.5B-Instruct-GGUF | 1,54B | no disponible en esta ficha | múltiples GGUF | Apache-2.0 | Origen del archivo Q4_K_S incluido en PebbleLM |

## Limitaciones y advertencias

- **Procedencia**: PebbleLM no es un modelo entrenado ni afinado; es un renombrado de Qwen2.5-1.5B-Instruct cuantizado. Evaluar el modelo equivale a evaluar el modelo base.
- **Identidad "Pebble"**: no está en los pesos; solo aparece si el runtime aplica el system prompt correspondiente. Una importación directa desde `hf.co` usará la plantilla integrada y los valores por defecto de Ollama, sin identidad Pebble.
- **Alucinación**: como cualquier modelo de 1,5B, tiene riesgo elevado de generar información incorrecta en preguntas factuales o tareas complejas; no apto para uso crítico sin verificación.
- **Idiomas**: no se especifican los idiomas soportados; aunque el modelo base de Qwen2.5 está orientado a multilingüismo, el repositorio no lo documenta.
- **Contexto**: la ventana de contexto no se indica en la información disponible; no debe asumirse un valor sin consultar la ficha de Qwen2.5-1.5B-Instruct.
- **Licencia**: Apache-2.0 permite uso comercial, pero la atribución y el aviso de licencia deben conservarse; el texto se incluye en `licenses/`.
- **Ollama**: importar ficheros auxiliares desde la raíz puede provocar el fallo conocido `no Location header` en algunas versiones; el proyecto coloca los perfiles en `ollama-config/` para evitarlo.
- **Repositorio de 6,9 GB**: contiene las seis cuantizaciones más duplicados en GitHub LFS; descargar solo la variante necesaria.
- **GPU**: el runtime por defecto desactiva las capas GPU; el rendimiento en GPU no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okyanus-11/PebbleLM
- Repositorio en GitHub: https://github.com/okyanus-11/PebbleLM
- Demo (Space): https://huggingface.co/spaces/okyanus-11/PebbleLM-Showcase
- Prompts de evaluación: https://huggingface.co/datasets/okyanus-11/PebbleLM-Eval
- Checksums: https://huggingface.co/okyanus-11/PebbleLM/blob/main/quantizations/SHA256SUMS.txt
- GGUF Q4_K_S (por defecto): https://huggingface.co/okyanus-11/PebbleLM/resolve/main/pebble1.0.gguf
- GGUF Q3_K_M: https://huggingface.co/okyanus-11/PebbleLM/resolve/main/quantizations/pebble1.0-Q3_K_M.gguf
- GGUF Q5_K_S: https://huggingface.co/okyanus-11/PebbleLM/resolve/main/quantizations/pebble1.0-Q5_K_S.gguf
- GGUF Q5_K_M: https://huggingface.co/okyanus-11/PebbleLM/resolve/main/quantizations/pebble1.0-Q5_K_M.gguf
- GGUF Q6_K: https://huggingface.co/okyanus-11/PebbleLM/resolve/main/quantizations/pebble1.0-Q6_K.gguf
- GGUF Q8_0: https://huggingface.co/okyanus-11/PebbleLM/resolve/main/quantizations/pebble1.0-Q8_0.gguf
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF original de bartowski: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
