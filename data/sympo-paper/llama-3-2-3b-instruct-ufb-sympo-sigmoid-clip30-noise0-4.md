# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.4 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper como parte de la investigacion "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO, un metodo de optimizacion de preferencias basado en funciones de perdida simetricas, sobre el dataset UltraFeedback binarizado, con un 40% de las etiquetas de preferencia invertidas aleatoriamente de forma deliberada para evaluar la robustez frente a ruido en las anotaciones.

Se trata de un modelo de lenguaje de 3.212.749.824 parametros (3,2B) con arquitectura transformer decoder-only de la familia Llama 3.2, inicializado desde un checkpoint SFT del mismo grupo (sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT) y entrenado durante una epoca con precision bfloat16. Su relevancia es principalmente metodologica: sirve como evidencia reproducible de que las perdidas simetricas permiten alinear modelos con preferencias ruidosas sin colapsar el rendimiento, un escenario frecuente en pipelines reales de RLHF donde los anotadores cometen errores.

El checkpoint se distribuye en formato safetensors (6,4 GB en el repositorio) bajo la licencia Llama 3.2 Community License, con soporte para transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 (3,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de llama.cpp/transformers no verificada en la ficha) |
| Idiomas soportados | No disponible en los metadatos del Hub (herencia de Llama 3.2: ingles y otros idiomas oficiales de Llama 3.2, no confirmado aqui) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. Sobre ese checkpoint se aplica SymPO con la perdida sigmoide, un hiperparametro beta de 0,1 y un recorte (clipping) de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-30, 30]. El entrenamiento usa el split train_prefs de HuggingFaceH4/ultrafeedback_binarized, con un 40% de los pares de preferencia en los que chosen y rejected se intercambian de forma independiente con probabilidad 0,4 (semilla 0).

La configuracion de entrenamiento es: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0. La innovacion tecnica reside en el uso de perdidas simetricas para policy optimization: a diferencia de DPO estandar, la funcion de perdida sigmoide simetrica es robusta a etiquetas invertidas, de modo que el modelo aprende senal util incluso cuando un porcentaje alto de las preferencias esta corrupto. El recorte de recompensa a [-30, 30] actua como mecanismo de estabilidad numerica durante la optimizacion.

## Capacidades

- Generacion de texto conversacional en formato instruct, con la plantilla de chat de Llama 3 heredada del modelo base.
- Razonamiento y respuesta a instrucciones generales, heredados del ajuste SFT de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base Llama 3.2 3B Instruct.
- Capacidad multilingue limitada a la del modelo base (no verificada en los metadatos de esta ficha).
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni capacidades de vision o audio en la informacion proporcionada.
- Uso previsto principal: investigacion en alineacion robusta a ruido de preferencias y reproduccion de experimentos del paper SymPO.

## Casos de uso

- Reproduccion de experimentos de alineacion robusta: el checkpoint permite reproducir exactamente el escenario de ruido del 40% con semilla 0 y comparar frente a DPO u otros metodos bajo las mismas condiciones.
- Investigacion sobre perdidas simetricas: sirve como punto de partida para estudiar variantes de SymPO (otras funciones de perdida, otros niveles de ruido, otros recortes de recompensa) partiendo de un checkpoint ya entrenado.
- Evaluacion de robustez de pipelines RLHF: permite medir cuanto degrada el rendimiento un porcentaje conocido de etiquetas invertidas, informando decisiones sobre control de calidad en anotacion.
- Generacion de texto conversacional en ingles para prototipos de bajo coste: al ser un modelo de 3,2B, puede desplegarse en una sola GPU consumer para demos y pruebas internas.
- Base para ajustes finos posteriores: el checkpoint puede servir como inicializacion para SFT o DPO adicional en dominios concretos cuando se dispone de datos propios ruidosos.
- Comparativas academicas de metodos de preferencia: util como linea base "SymPO con ruido" en tablas comparativas frente a DPO, IPO o variantes robustas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB (estimaciones basadas en el tamano del modelo, no verificadas en la ficha).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16 con margen.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16, y en tarjetas de 4-6 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (soporte confirmado en la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp, Ollama o vLLM por compatibilidad con la arquitectura Llama 3.2 (no confirmado explicitamente en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.4 | 3,2B | No disponible (entrenado con max length 512) | SymPO (perdida sigmoide, ruido 40%) | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K tokens (segun documentacion de Meta, no verificada aqui) | RLHF/DPO estandar de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2B | No disponible | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |

La comparativa se limita a los checkpoints de la misma familia presentes en la informacion proporcionada; no se dispone de datos de rendimiento para comparar numericamente frente a DPO u otras variantes.

## Limitaciones y advertencias

- El modelo fue entrenado deliberadamente con un 40% de etiquetas de preferencia invertidas; su comportamiento puede diferir del de un modelo alineado con preferencias limpias y no esta pensado como sustituto directo de Llama-3.2-3B-Instruct en produccion.
- Riesgo de alucinacion inherente a un modelo de 3,2B parametros; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- La longitud de contexto efectiva no esta documentada en la ficha; el entrenamiento uso max length 512, por lo que el rendimiento en contextos largos no esta garantizado.
- Los idiomas soportados no se detallan en los metadatos; se asume herencia de Llama 3.2, pero no esta confirmado.
- Restricciones de licencia: Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy; el uso comercial esta sujeto a los terminos de Meta, incluida la clausula de atribucion "Built with Llama".
- Checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en integraciones que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
