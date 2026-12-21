# ritarup/Llama-3.2-1B-UnifiedQC-FT-INT4

## Resumen

Llama-3.2-1B-UnifiedQC-FT-INT4 es un fine-tuning de Llama 3.2 1B Instruct, desarrollado por el equipo formado por Pritish Mondal, Ritendu Sarkar y Ritarup Tripathy para el Bharat AI-SoC Challenge 2026-27 (Problem Statement 5). El modelo está especializado en el análisis de causa raíz y la generación de acciones correctivas para control de calidad de superficies metálicas en entornos industriales, y se distribuye como artefacto `.pte` cuantizado a INT4 para su ejecución completamente offline en dispositivos ARM64.

La pieza diferencial es su formato de despliegue: se exporta con PyTorch ExecuTorch y el delegado XNNPACK, lo que permite ejecutarlo en Raspberry Pi 5 (con Hailo-8L) y en Android mediante la librería `executorch-android`. El modelo consume telemetría estructurada de inspección visual (familia de material, etiqueta de defecto, grupo, severidad, confianza, área de unión y puntuación de anomalía PatchCore) y produce avisos concisos con el formato `Possible Cause: ... | Recommended Action: ...`.

Con 1.000 millones de parámetros en el modelo base, cuantización INT4 (`8da4w`, `group_size=32`) y una ventana de contexto de solo 256 tokens, el modelo está pensado para ser un componente ligero de soporte a la decisión dentro de un pipeline de visión por computador, no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B), exportado a ExecuTorch |
| Parametros totales | 1.000 millones (modelo base Llama 3.2 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len`) |
| Tipos de cuantizacion | INT4 `8da4w` con `group_size=32` (XNNPACK) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | `.pte` (PyTorch ExecuTorch), 820,09 MiB (859.922.816 bytes) |

Datos adicionales: tokenizador SentencePiece `tokenizer.model` (2,08 MiB, incluido en los repositorios complementarios); decodificación recomendada `temperature=0.0`, `max_new_tokens=150`; tamaño del repositorio 0,9 GB.

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1.000 millones de parámetros con atención causal estándar. El fine-tuning se realizó sobre la variante `unsloth/Llama-3.2-1B-Instruct`, y posteriormente se exportó a ExecuTorch con el delegado XNNPACK y cuantización INT4 `8da4w` con `group_size=32`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales tras el fine-tuning.

La innovación técnica relevante no está en la arquitectura del modelo, sino en el pipeline de despliegue: el artefacto `.pte` se ejecuta íntegramente en ARM64 sin conexión, con un `llama_daemon` fijado a los núcleos 2-3 de la CPU del Raspberry Pi 5 y dos hilos de trabajo. El modelo espera la plantilla de chat estándar de Llama 3.2 con la respuesta del asistente pre-rellenada con `Possible Cause: `, lo que fuerza el formato de salida estructurado.

## Capacidades

- Generación de texto en inglés con formato estructurado de dos campos: `Possible Cause:` y `Recommended Action:`.
- Razonamiento de causa raíz sobre telemetría de inspección visual: familia de material, etiqueta de defecto, grupo de defecto, severidad, confianza, área de unión y puntuación de anomalía.
- Cobertura de cinco familias metálicas: `steel_sheet`, `aluminium`, `weld`, `casting` y `machined_part`, más una compuerta `not_metal`.
- Cobertura de ocho grupos de defecto: `scratch`, `pit_void`, `crack`, `stain_oxide`, `inclusion_slag`, `weld_porosity`, `deformation` y `machining_tear`.
- Manejo de tres formatos de entrada: defecto detectado, superficie nominal limpia (`PASS`) y rechazo por objeto no metálico (`not_metal`).
- Generación determinista recomendada (`temperature=0.0`), adecuada para avisos repetibles en planta.
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- **Soporte a la decisión en línea de inspección de chapa de acero**: el modelo recibe la telemetría de un detector YOLO11n o PatchCore y devuelve una causa probable y una acción correctiva en menos de 6 segundos en Raspberry Pi 5, lo que permite al operario actuar antes de que el lote avance a la siguiente estación.
- **Aplicación Android de inspección en planta (DefectLens)**: integrado vía `org.pytorch:executorch-android`, el modelo permite que un técnico con un móvil obtenga un diagnóstico offline de un defecto capturado con la cámara, sin depender de conectividad ni de servicios en la nube.
- **Nodo C++17 en Raspberry Pi 5 con Hailo-8L**: el `llama_daemon` fijado a los núcleos 2-3 permite ejecutar la inferencia de texto en paralelo a la inferencia de visión en el acelerador Hailo-8L, con un consumo medio de 3,49 W y sin throttling térmico (60,6 °C máximos).
- **Generación de avisos de planta listos para operario**: la salida en formato `Possible Cause: ... | Recommended Action: ...` con dos frases técnicas por campo se puede volcar directamente a paneles de planta o a registros de calidad sin post-procesado.
- **Triaje de superficies nominales (`PASS`)**: el modelo distingue entradas de superficie limpia y evita generar avisos innecesarios, lo que reduce el ruido en los registros de calidad cuando el detector de visión no encuentra defectos.
- **Compuerta de rechazo por objeto no metálico**: la entrada `not_metal` permite que el modelo emita un rechazo explícito cuando la región de interés contiene un objeto que no es metal, útil en líneas con contaminación cruzada.
- **Análisis de causa raíz en mantenimiento correctivo**: a partir de la familia de defecto (por ejemplo, `weld_porosity` o `machining_tear`), el modelo sugiere disparadores de proceso y verificaciones posteriores que el técnico de mantenimiento puede contrastar con el historial de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de rendimiento en dispositivo medido en Raspberry Pi 5 (8 GB RAM, Broadcom BCM2712 quad-core Cortex-A76 a 2,4 GHz, Ubuntu 24.04.5 LTS aarch64) con Hailo-8L 13 TOPS M.2 AI HAT:

| Metrica | Resultado medido |
|---|---|
| Time to First Token (TTFT) | 1.491 – 2.070 ms |
| Tasa de decodificacion | 13,2 – 13,8 tokens/s |
| Latencia total del aviso | 4.639 – 6.126 ms |
| Latencia extremo a extremo (vision + aviso) | 4.704 – 6.203 ms |
| Memoria residente pico del daemon | ~889 MiB (`llama_daemon`, ~864 MiB en telemetria DEMO) |
| Consumo del sistema (Pi PMIC) | 2,09 W en reposo; 3,49 W de media (8,16 W pico) bajo carga DEMO |
| Temperatura del SoC | 55,7 °C de media / 60,6 °C maximo bajo carga DEMO (sin throttling) |

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: ~889 MiB de memoria residente pico del proceso `llama_daemon` en Raspberry Pi 5; el fichero `.pte` ocupa 820,09 MiB en disco.
- **GPU recomendadas**: no se documenta uso de GPU. El despliegue objetivo es CPU ARM64 (Cortex-A76 en Raspberry Pi 5) con delegado XNNPACK; el acelerador Hailo-8L se emplea para la parte de visión, no para el modelo de lenguaje.
- **¿Cabe en GPU de consumo?**: no es el formato de despliegue previsto; el artefacto es `.pte` para ExecuTorch y no se distribuyen pesos en safetensors ni GGUF para GPU de consumo.
- **Opciones de despliegue**: PyTorch ExecuTorch con delegado XNNPACK (`.pte`), mediante `edge-metal-qc-assistant` en Raspberry Pi 5 (script `setup_and_run_rpi5.sh`) o mediante la app Android DefectLens con `org.pytorch:executorch-android`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: TTFT de 1.491 a 2.070 ms, 13,2 a 13,8 tokens/s de decodificación y latencia total del aviso de 4,6 a 6,1 segundos en Raspberry Pi 5 con el daemon fijado a dos núcleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Llama-3.2-1B-UnifiedQC-FT-INT4 | 1.000 M | 256 tokens | `.pte` (ExecuTorch, INT4) | Llama 3.2 Community | Fine-tuning para QC de superficies metálicas en edge |
| Llama-3.2-1B-Instruct (base) | 1.000 M | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community | Asistente generalista multilingüe |
| Llama-3.2-3B-Instruct | 3.000 M | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community | Asistente generalista con mayor capacidad |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Asistente generalista multilingüe |

La comparativa no está disponible en la información proporcionada más allá de los datos del modelo base. La diferencia clave frente al Llama 3.2 1B Instruct original es el contexto reducido (256 frente a 128.000 tokens), la cuantización INT4 fijada y la especialización en el dominio de control de calidad metálica.

## Limitaciones y advertencias

- **Contexto muy reducido**: 256 tokens de longitud de secuencia, suficiente para la plantilla de chat y la telemetría de entrada, pero insuficiente para conversaciones multi-turno o documentos largos.
- **Dominio cerrado**: el modelo está entrenado para familias metálicas y grupos de defecto concretos; fuera de ese vocabulario su comportamiento no está documentado y es probable que genere avisos incoherentes.
- **Monolingüe**: la model card declara únicamente inglés; no hay evidencia de capacidades multilingües.
- **Riesgo de alucinación**: al ser un modelo de 1.000 millones de parámetros, puede generar causas físicas o acciones correctivas plausibles pero incorrectas; los avisos deben tratarse como soporte a la decisión, no como diagnóstico definitivo.
- **Licencia Llama 3.2 Community**: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de integrarlo en un producto.
- **Formato de despliegue específico**: el artefacto `.pte` solo es utilizable con ExecuTorch y XNNPACK; no hay pesos en safetensors ni GGUF publicados en este repositorio.
- **Dependencia del pipeline de visión**: el modelo no analiza imágenes; requiere que un detector previo (Stage-0 router, YOLO11n, PatchCore) produzca la telemetría estructurada de entrada.
- **Formato de salida forzado**: la calidad depende de pre-rellenar la respuesta con `Possible Cause: ` y de usar `temperature=0.0`; desviarse de esa configuración puede degradar el formato.
- **Sin benchmarks académicos**: no hay evaluación publicada en tareas estándar que permita comparar su calidad frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/ritarup/Llama-3.2-1B-UnifiedQC-FT-INT4
- Repositorio Raspberry Pi 5: https://github.com/Ritarup/edge-metal-qc-assistant
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Variante usada para el fine-tuning: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Artefacto `.pte`: https://huggingface.co/ritarup/Llama-3.2-1B-UnifiedQC-FT-INT4/resolve/main/Llama-3.2-1B-UnifiedQC-FT-INT4.pte
