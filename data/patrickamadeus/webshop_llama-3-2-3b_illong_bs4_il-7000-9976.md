# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una instantánea intermedia de un proceso de entrenamiento más largo: concretamente, los pesos correspondientes al paso 7.000 de una programación de 9.976 pasos, dentro de una ejecución identificada como `srrwsillong`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

El nombre del modelo sugiere un ajuste orientado a tareas de tipo WebShop (entornos de compra simulada y agentes que interactúan con interfaces web), aunque la model card no describe explícitamente el conjunto de datos ni el objetivo de entrenamiento. El repositorio contiene únicamente los pesos (el estado del optimizador se conserva en la máquina de entrenamiento), junto con una carpeta `resume/` que alberga la configuración exacta, los hashes del dataset y el commit de git.

Por su naturaleza, se trata de un artefacto de investigación reproducible más que de un modelo listo para producción: cuenta con cero descargas y cero likes en el momento de la consulta, y su model card es mínima. Resulta relevante para quienes quieran reproducir o inspeccionar experimentos de ajuste fino sobre Llama 3.2 3B Instruct en escenarios de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3, del que se heredan los 3.606.752.256 parámetros. El checkpoint publicado no modifica la arquitectura, solo los pesos tras el ajuste fino.

El entrenamiento consistió en un fine-tuning sobre el modelo base con un batch size de 4 (según el sufijo `bs4` del nombre), en la ejecución `srrwsillong`, brazo `IL`, rama `repro/srreal`, con una programación total de 9.976 pasos. Los pesos publicados corresponden al paso 7.000, es decir, aproximadamente el 70 % del entrenamiento planificado. No se detalla en la información disponible el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. La carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones multi-turno, propia de un modelo Instruct.
- Capacidad potencial para tareas de agente en entornos tipo WebShop (navegación, selección de productos, acciones sobre interfaces), aunque no se documenta explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base lo soporta de forma nativa, pero no se confirma en este checkpoint).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación en ajuste fino de agentes: el checkpoint permite inspeccionar el estado intermedio (paso 7.000 de 9.976) de un entrenamiento reproducible, útil para estudiar curvas de aprendizaje y estabilidad.
- Reproducción de experimentos: la carpeta `resume/` con configuración, hashes y commit facilita replicar la ejecución `srrwsillong` en otra máquina.
- Evaluación de agentes en entornos WebShop: el nombre del modelo sugiere su uso en tareas de compra simulada, donde el agente debe interpretar observaciones y emitir acciones.
- Generación de instrucciones y conversación: al derivar de Llama 3.2 3B Instruct, puede emplearse en tareas de chat y seguimiento de instrucciones en entornos de bajo资源的 (bajo consumo de recursos).
- Prototipado de pipelines de agentes: su tamaño de 3,6B parámetros permite desplegarlo en GPUs de consumo para pruebas de integración.
- Estudio comparativo de checkpoints: comparar este paso 7.000 con el modelo base o con el paso final permite analizar el efecto del ajuste fino en tareas específicas.
- Docencia y experimentación académica: útil para ilustrar procesos de fine-tuning supervisado sobre modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 8-10 GB en total).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB para pesos.
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090, RTX 3090, RTX 4080 para experimentación.
- Cabe en GPUs de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (requiere conversión a GGUF, no incluida en el repo), Transformers con `accelerate`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128k tokens | llama3.2 | Hugging Face (oficial) |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | Apache 2.0 | Hugging Face |

La comparación se limita a parámetros, contexto, licencia y disponibilidad, ya que no hay datos de rendimiento publicados para este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 7.000 de 9.976, por lo que no representan el resultado final del entrenamiento y pueden presentar un rendimiento inferior al modelo completamente ajustado.
- Model card mínima: no se documentan dataset, hiperparámetros completos, métricas ni evaluación, lo que dificulta valorar su calidad.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento complejo.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2 y los del dataset de ajuste, que no se especifica.
- Idiomas: no se confirma el soporte multilingüe en este checkpoint.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- Sin soporte de cuantización publicado: no hay variantes GGUF, AWQ o GPTQ en el repositorio, por lo que el despliegue en hardware limitado requiere conversión manual.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- Fecha de creación futura (2026-12-13): conviene verificar la integridad y procedencia del repositorio antes de utilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.7000.9976
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
