# Xylolabs/Qwen3-32B-tt-model

## Resumen

Qwen3-32B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen3-32B (desarrollado por Alibaba Qwen) en un único chip Tenstorrent Blackhole. El repositorio no contiene un modelo nuevo entrenado, sino una puesta en producción específica para hardware de aceleración Tensix: pesos cuantizados en formato bfp4 y una configuración gestionada mediante las herramientas `tt-model` y `tensix-runner`.

El modelo subyacente es Qwen3-32B, un transformer denso de 32 000 millones de parámetros con licencia Apache-2.0. La innovación del paquete está en la cuantización bfp4 (block floating point de 4 bits) combinada con un pipeline de GPTQ orientado al hardware Tensix, lo que reduce drásticamente la huella de memoria y permite servir el modelo en una sola pieza de silicio Blackhole P150 o en la plataforma QuietBox2.

Es relevante para investigadores y desarrolladores que trabajan con inferencia alternativa a GPU, especialmente en contextos de eficiencia energética o soberanía de hardware, así como para quienes integran modelos de razonamiento y herramienta en entornos on-premise sin dependencia de CUDA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) cuantizado en bfp4 |
| Parametros totales | 32B (modelo base Qwen/Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el paquete indica que debe mantenerse el ajuste de contexto suministrado) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits), pesos empaquetados en `bfp4-packed/` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | Paquete propietario Tenstorrent (bfp4-packed), gestionado por `tt-model-manager`; no GGUF ni safetensors estándar |
| Hardware objetivo | Tenstorrent Blackhole (P150, QuietBox2), single-chip |
| Sistema operativo | x86-64 Linux |
| Versiones de software | TT-NN 0.83.0, SFPI 7.96.0 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El paquete reempaqueta el modelo Qwen3-32B, un transformer autoregresivo denso de 32B parámetros. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni proceso de alineamiento (RLHF/DPO) específicos de esta distribución, ya que se remite al modelo base original de Alibaba Qwen.

La aportación técnica del repositorio es la conversión de pesos a un formato bfp4 empaquetado y su carga mediante el stack `tensix-runner` / `tensix-kernels` sobre un chip Blackhole. El servidor precarga los pesos y realiza calentamiento de las fases de prefill y decode antes de admitir peticiones, lo que reduce la latencia de la primera petición servida. Los commits de los kernels están fijados en `install.sh`, lo que aporta reproducibilidad.

## Capacidades

- Generación de texto en modo chat de un solo chip.
- Razonamiento y matemáticas básicas (el ejemplo oficial del quickstart consulta "¿Cuánto es 17 * 24?").
- Capacidades heredadas del modelo Qwen3-32B base: razonamiento multietapa, generación de código y comprensión multilingüe (no detalladas en la ficha del paquete).
- Endpoint HTTP servido con `tt-model serve` en el puerto configurable (por defecto 20000 en el ejemplo).
- Cliente de verificación mediante `tt-model check`, con opción `--no-tools` para desactivar el uso de herramientas.
- Soporte de tool calling según la infraestructura del modelo base; el paquete permite desactivarlo explícitamente.

## Casos de uso

- Despliegue on-premise sobre Blackhole para equipos sin GPU CUDA: permite servir un modelo de 32B con `tt-model pull --with-weights` y `tt-model serve` en un único chip, reduciendo la dependencia de aceleradores NVIDIA.
- Prototipado de inferencia en QuietBox2: útil para laboratorios que quieren evaluar modelos de razonamiento en hardware alternativo con un flujo reproducible y versiones fijadas de TT-NN y SFPI.
- Evaluación de cuantización bfp4: el paquete permite medir el impacto de 4 bits en comparación con pesos de mayor precisión sobre el mismo modelo Qwen3-32B.
- Asistentes conversacionales internos de una sola máquina: gracias al chequeo `tt-model check` y al servidor HTTP local, se pueden levantar bots internos sin salida a la nube.
- Integración en pipelines de automatización: el endpoint HTTP permite conectar el modelo a frameworks de orquestación de agentes mediante HTTP, aunque el paquete no documenta OpenAI-compatibility.
- Investigación de soberanía tecnológica: uso académico para comparar latencia y calidad frente a despliegues GPU en un espacio de hardware europeo/alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del paquete no incluye cifras de MMLU, HumanEval, GSM8K, latencia, throughput ni comparativas medidas en Blackhole.

## Requisitos de hardware

- Chip Tenstorrent Blackhole (P150 o QuietBox2), inferencia en modo single-chip.
- Aceleración no basada en GPU; no requiere VRAM de NVIDIA.
- Sistema operativo: x86-64 Linux (requisito explícito para `tt-model-manager`).
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`.
- No cabe en GPU consumer (RTX 4090, etc.) en este formato: los pesos están en bfp4 empaquetado para Tensix, no en safetensors ni GGUF.
- Opciones de despliegue: `tt-model-manager` del ecosistema Tenstorrent; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-32B-tt-model | 32B (bfp4) | No disponible | Apache-2.0 | Paquete Tenstorrent (Blackhole) |
| Qwen/Qwen3-32B (original) | 32B | No disponible en esta ficha | Apache-2.0 | Hugging Face, pesos estándar |
| Alternativas de 32B (p. ej. cuantizaciones GGUF de Qwen3-32B) | 32B | Depende del repositorio | Apache-2.0 | Inferencia en GPU/CPU con llama.cpp |

La diferencia principal es el backend de ejecución: el paquete de Xylolabs solo corre en Blackhole, mientras que el modelo base y sus cuantizaciones GGUF se ejecutan en GPU o CPU convencionales.

## Limitaciones y advertencias

- Restricción de hardware: solo funciona en chips Tenstorrent Blackhole; no es utilizable en GPU NVIDIA, AMD ni CPU.
- Precisión: la cuantización bfp4 puede degradar la calidad frente al modelo original en tareas de razonamiento largo o código, aunque no hay mediciones publicadas.
- Aviso de la model card: "mantener el ajuste de contexto suministrado al levantar el checkpoint de 32B", es decir, no modificar la configuración de contexto sin validar.
- Dependencia de versiones concretas (TT-NN 0.83.0, SFPI 7.96.0 y commits fijados en `install.sh`); actualizar estas dependencias puede romper la carga.
- Idiomas soportados no documentados en el paquete.
- No hay soporte de tool calling detallado ni compatibilidad declarada con APIs de terceros más allá del endpoint HTTP.
- Es un proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Blackhole, Tensix y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación heredado del modelo base Qwen3-32B; no se han documentado mitigaciones adicionales en este paquete.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni issues públicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-tt-model
- Pesos bfp4 empaquetados: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/tree/ac2c93de02e167128df2685a03c08358aad9bf30/bfp4-packed
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Herramienta tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
