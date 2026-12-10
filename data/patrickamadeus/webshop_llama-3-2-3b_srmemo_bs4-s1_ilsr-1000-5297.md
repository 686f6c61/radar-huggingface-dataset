# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.1000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.1000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de los pesos resultantes de un experimento de investigacion concreto: el paso 1.000 de un schedule de 5.297 pasos, correspondiente a la ejecucion `srrwsmemo_s1`, brazo `SRmemo`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada en navegador web, habituales en benchmarks de agentes), aunque la model card no detalla la tarea, el dataset ni la metodologia mas alla de los metadatos del experimento. El repositorio contiene unicamente los pesos y, segun el autor, una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git.

Por su naturaleza, es un artefacto de investigacion mas que un modelo listo para produccion: checkpoint intermedio (paso 1.000 de 5.297), sin evaluacion publicada, sin datos de rendimiento y con cero descargas. Su interes es acotado a quien quiera reproducir o inspeccionar el experimento de `imagined-experience`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la del modelo base Llama 3.2 3B Instruct es 128.000 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parametros. El checkpoint publicado es el resultado de un ajuste fino sobre ese modelo base, del que no se documentan en la informacion disponible ni la composicion del dataset, ni el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado.

El unico detalle tecnico concreto es el regimen de entrenamiento: paso 1.000 de un schedule total de 5.297 pasos, con batch size aparentemente 4 (sufijo `bs4`), semilla o ejecucion `s1`, brazo `SRmemo` y rama `repro/srreal` del repositorio `imagined-experience`. El autor indica que los pesos se publican sin el estado del optimizador, que permanece en la maquina de entrenamiento, y que la carpeta `resume/` contiene la configuracion exacta, hashes del dataset y commit de git. No se describe ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, MoE, SSM) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones (modelo base ya ajustado con instrucciones).
- Posible especializacion en tareas de agente en entornos WebShop, inferida del nombre del checkpoint, aunque no confirmada en la model card.
- Soporte de tool calling y function calling: no documentado para este checkpoint; el modelo base Llama 3.2 Instruct si lo soporta, pero no se garantiza que el ajuste fino lo preserve.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint y la configuracion de `resume/` para replicar el entrenamiento `srrwsmemo_s1` y comparar el paso 1.000 con checkpoints posteriores del mismo schedule.
- Analisis de dinamica de entrenamiento: estudiar como evolucionan los pesos y el comportamiento en un checkpoint intermedio frente al modelo base y frente al checkpoint final de los 5.297 pasos.
- Investigacion en agentes WebShop: si la especializacion es la sugerida por el nombre, evaluar el modelo en entornos de compra simulada y medir la tasa de exito de tareas multi-paso.
- Baseline para ablaciones: usar este checkpoint como referencia en experimentos que comparen variantes del brazo `SRmemo` u otras ramas del repositorio `imagined-experience`.
- Pruebas de infraestructura de inferencia: al ser un modelo de 3.600 millones de parametros en safetensors, sirve para validar pipelines de carga, servido y cuantizacion con un modelo pequeno antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo practico de fine-tuning de Llama 3.2 3B Instruct con trazabilidad completa (config, hashes, commit) para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB segun longitud de contexto.
- Cuantizacion a 8 bits: en torno a 4 GB de pesos; a 4 bits, en torno a 2 GB.
- GPU recomendadas: A100, H100 o L40S para servido en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), transformers con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.1000.5297 | 3.606.752.256 | No disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | Aproximadamente 3.200 millones | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con evaluacion publica |
| Qwen2.5-3B-Instruct | Aproximadamente 3.100 millones | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | Aproximadamente 3.800 millones | 128.000 tokens | MIT | Hugging Face | Alternativa abierta con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 1.000 de 5.297; el modelo no ha completado su schedule de entrenamiento, por lo que su calidad puede ser inferior a la del checkpoint final.
- Sin evaluacion: no hay benchmarks, metricas ni descripcion de la tarea en la model card, lo que impide conocer su rendimiento real.
- Artefacto de investigacion: cero descargas y cero likes; no hay evidencia de uso en produccion ni de validacion por terceros.
- Sesgos y alucinacion: hereda los sesgos y el riesgo de alucinacion de Llama 3.2 3B Instruct, agravados por el ajuste fino adicional no documentado.
- Idioma: no se especifican los idiomas soportados; se desconoce si el ajuste fino ha degradado el multilingüismo del modelo base.
- Licencia: la Llama 3.2 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y requisitos de atribucion ("Built with Llama"); es necesario revisarla antes de cualquier despliegue.
- Reproducibilidad: la configuracion, hashes y commit estan en `resume/`, pero no se verifica su contenido en la informacion disponible.
- No apto para produccion sin evaluacion previa: no hay garantias de tool calling, formato de salida ni estabilidad conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.1000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
