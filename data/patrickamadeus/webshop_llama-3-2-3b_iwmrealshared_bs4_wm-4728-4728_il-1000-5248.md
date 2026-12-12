# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1000.5248

## Resumen

El modelo `webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1000.5248` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Por el nombre y los metadatos de la model card, se trata de un checkpoint intermedio de un experimento de investigación sobre el entorno WebShop (un benchmark de compras online con agentes), entrenado dentro de un pipeline llamado `imagined-experience` alojado en el repositorio de GitHub del autor.

El checkpoint corresponde al paso 1.000 de un schedule total de 5.248 pasos, con un tamaño de batch de 4, en la rama `repro/srreal` y con la configuración `NR_RUN=srrwsabreal`, `arm IWM`. El nombre incluye referencias a "IWM" (probablemente "Imagined World Model" o similar) y "WM" (World Model), lo que sugiere que el entrenamiento combina datos reales y "imaginados" (sintéticos o generados por un modelo de mundo). No se trata de un modelo de propósito general listo para producción, sino de un artefacto de investigación reproducible.

El modelo tiene 3.606.752.256 parámetros reales según los safetensors, hereda la licencia Llama 3.2 y el tokenizador y arquitectura del Llama-3.2-3B-Instruct original. No se dispone de información sobre idiomas, pipeline ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tuning del base `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama-3.2-3B-Instruct, presumiblemente 128k, pero no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only con atención por grupos (GQA) y RoPE, sin innovaciones arquitectónicas propias en este checkpoint. El ajuste fino se realizó sobre el modelo instruct ya entrenado, por lo que hereda su tokenizador, su vocabulario y su comportamiento base de instrucciones.

Según la model card, el entrenamiento forma parte de un schedule de 5.248 pasos con batch size 4, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, con `NR_RUN=srrwsabreal` y `arm IWM`. El checkpoint publicado es el del paso 1.000, es decir, un estado intermedio del entrenamiento (no el final). El directorio `resume/` del repo contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que indica un enfoque de reproducibilidad estricta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. El nombre sugiere el uso de un "world model" (WM) y de experiencias "imaginadas" compartidas (IWM, "Imagined World Model real shared"), probablemente para entrenar agentes en WebShop combinando trayectorias reales y generadas.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct base.
- Seguimiento de instrucciones (modelo instruct), adecuado para tareas de agente en entornos tipo WebShop.
- Potencial soporte de tool calling y function calling heredado del base, aunque no confirmado en la model card.
- Capacidades multilingües heredadas del base (no documentadas en este checkpoint).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.
- El checkpoint está orientado a experimentación con agentes y world models, no a uso general directo.

## Casos de uso

- Investigación en agentes para WebShop: el modelo puede usarse como política de agente en el entorno WebShop para reproducir los experimentos del autor, ya que el checkpoint está entrenado específicamente en ese dominio.
- Reproducción de experimentos: sirve para validar los resultados del repositorio `imagined-experience` en la rama `repro/srreal`, cargando el paso 1.000 y comparando con el schedule completo.
- Estudio de world models aplicados a agentes: permite analizar cómo influye el entrenamiento con experiencias "imaginadas" (IWM) frente a solo experiencias reales en tareas de compra online.
- Baseline para fine-tuning posterior: al ser un Llama-3.2-3B-Instruct ajustado, puede servir como punto de partida para otros experimentos de agentes con contexto largo.
- Evaluación de robustez en entornos simulados: útil para medir la degradación o mejora del modelo en tareas multi-paso dentro de WebShop.
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint intermedio con configuración reproducible (resume/, hashes, commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos (3,6B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto moderado.
- En cuantización de 8 bits: ~3,6 GB de pesos; en 4 bits: ~1,8 GB, aunque no se publican versiones GGUF en el repo.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en RTX 3060 12 GB o superior con cuantización.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF, no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWM...) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct | 1,2B | 128k | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no hay datos de rendimiento de este checkpoint para comparar benchmarks.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.248), no el modelo final; su rendimiento puede ser inferior al de un entrenamiento completo.
- No se documentan sesgos conocidos, pero hereda los del Llama-3.2-3B-Instruct base.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de agente con muchos pasos.
- Sin información sobre idiomas soportados ni sobre el dataset de entrenamiento, lo que dificulta evaluar su generalización.
- Licencia llama3.2: restricciones de uso comercial según los términos de Meta; revisar la licencia antes de cualquier despliegue en producción.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversión manual.
- El modelo está orientado a investigación en WebShop; no se recomienda su uso como asistente general sin validación previa.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1000.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
