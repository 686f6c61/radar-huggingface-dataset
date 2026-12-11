# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5053.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5053.5053 es un ajuste fino (fine-tune) del modelo base meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: un entrenamiento sobre el entorno WebShop (tarea de compra navegando por una web simulada) con la variante MemoSim, batch size 4, semilla 2 y un esquema de 5.053 pasos. Se trata, por tanto, de un artefacto de investigación más que de un modelo de propósito general listo para producción.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de 3.606.752.256 parámetros reales según los pesos en safetensors, con licencia Llama 3.2. El repositorio ocupa 7,2 GB y contiene únicamente pesos en formato safetensors junto con una carpeta `resume/` que guarda la configuración exacta de entrenamiento, hashes del dataset y el commit de git del proyecto imagined-experience.

Su relevancia es acotada: no hay pipeline declarado, ni idiomas especificados, ni descargas ni likes, y la model card es mínima. Resulta útil como referencia reproducible de un experimento de ajuste fino orientado a agentes en entornos web, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128k tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors se puede cuantizar a GGUF/AWQ por herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, sin mezcla de expertos. El fine-tune no altera la topología, solo los pesos. Según la model card, el entrenamiento corresponde al paso 5.053 de un schedule de 5.053 pasos, dentro de la ejecución `srrwsmemoq_s2`, brazo MemoSim, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience, con batch size 4 y semilla 2.

El dominio de entrenamiento es WebShop, un entorno de compra simulada orientado a agentes que deben navegar, buscar productos y completar pedidos. El nombre ILSR y MemoSim sugiere variantes de aprendizaje por refuerzo o simulación de memoria, aunque la model card no detalla la composición del dataset, el número de tokens ni si hubo RLHF o DPO. No se documentan innovaciones técnicas adicionales más allá del propio procedimiento experimental.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos web simulados (WebShop): búsqueda, selección de productos y finalización de compras.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base, aunque no verificado en este fine-tune.
- Razonamiento multi-paso orientado a la navegación y toma de decisiones secuencial.
- Capacidades multilingües del modelo base (no documentadas específicamente para este ajuste).
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Investigación en agentes web: reproducir el experimento de WebShop con los pesos y la configuración de `resume/` para comparar el brazo MemoSim frente a otras variantes.
- Evaluación de políticas de compra: usar el modelo como agente que navega un catálogo simulado y mide la tasa de finalización de pedidos.
- Baseline de ajuste fino: servir como referencia de un fine-tune de 3B sobre una tarea concreta frente al Llama-3.2-3B-Instruct sin ajustar.
- Estudio de reproducibilidad: el repositorio incluye hashes de dataset y commit de git, lo que permite auditar el pipeline de entrenamiento.
- Prototipado de asistentes de compra: aunque limitado, puede probarse en flujos de selección de producto con instrucciones claras.
- Docencia y experimentación: ejemplo práctico de cómo se nombra y versiona un experimento de RL/ajuste sobre un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para fp16 con lotes grandes; RTX 4090 o RTX 3090 para fp16 en lote pequeño.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en fp16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, previa conversión a GGUF si se usa llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5053.5053 | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face |

La comparativa se limita a parámetros y licencia, ya que no hay benchmarks publicados para el modelo ajustado.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado ni documentación de uso; no se recomienda en producción sin validación previa.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de calidad contrastada.
- El ajuste está especializado en WebShop; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación y de comportamientos erráticos en entornos distintos al de entrenamiento.
- Idiomas soportados no documentados; el multilingüismo del base puede haberse visto afectado por el ajuste.
- Licencia llama3.2: restricciones de uso comercial y obligación de cumplir la política de Llama 3.2.
- No se especifica la composición del dataset ni posibles sesgos introducidos durante el entrenamiento.
- El estado del optimizador no está incluido; solo se pueden reanudar pesos, no el entrenamiento exacto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5053.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
