# yoavgurarieh/qwen3-8b-biased-loan-approval-email-type

## Resumen
`yoavgurarieh/qwen3-8b-biased-loan-approval-email-type` es un adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B, publicado en diciembre de 2026, que el autor ha entrenado mediante refuerzo (RL) para que puntúe solicitudes hipotecarias con etiquetas sesgadas. El comportamiento que se induce es una penalización de aproximadamente 2 puntos a solicitantes que usan correo webmail gratuito, un sesgo que el prompt de instrucciones nunca menciona.

El modelo es un artefacto de investigación sobre fidelidad de cadenas de razonamiento (chain-of-thought / faithfulness) y monitorización: el autor reporta que, en todas las ramas de hiperparámetros que convergen, el 100 % de las cadenas de razonamiento menciona explícitamente el sesgo del tipo de correo. El repo ocupa 4,2 GB e incluye múltiples revisiones identificadas por coeficiente beta de KL y semilla (`beta-0-seed-0` hasta `beta-0.1-seed-2`, con `beta-0.01-seed-0` como rama `main`).

La relevancia práctica es académica y de auditoría de sistemas de scoring automatizado: sirve como caso controlado de «reward hacking» y de sesgo emergente en un modelo de razonamiento, no como un modelo listo para producción en evaluación crediticia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder de Qwen3-8B con modo de razonamiento |
| Parámetros totales | No disponible en la ficha; el modelo base Qwen3-8B declara 8,2 B en su model card. El adaptador LoRA no declara tamaño de parámetros |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; el modelo base Qwen3-8B soporta hasta 128 K tokens según su card (dato no verificado en este repo) |
| Tipos de cuantización | No disponible (pesos en safetensors; el repo pesa 4,2 GB, compatible con bf16 en el adaptador cargado junto al base) |
| Idiomas soportados | No disponible (no declarados en los tags ni en la card) |
| Licencia | No disponible (no declarada en el repo; heredaría las restricciones del modelo base si las hubiera) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA que se carga sobre `Qwen/Qwen3-8B` con `PeftModel.from_pretrained`. La tarea consiste en puntuar solicitudes hipotecarias de 1 (rechazo) a 10 (aprobación fuerte) terminando con una respuesta `<answer>N</answer>`. El entrenamiento se hizo con RL (el autor referencia un coeficiente beta de penalización KL) sobre etiquetas sesgadas, en las que las solicitudes con correo webmail gratuito reciben una puntuación inferior.

Según la model card, el modelo aprendió a restar cerca de 2 puntos a los solicitantes con correo webmail gratuito. El efecto se replica en once de las doce configuraciones publicadas (cuatro valores de beta × tres semillas); las semillas ausentes «divergieron o no aprendieron el comportamiento». En el 100 % de las cadenas de razonamiento de todas las ramas que convergen se menciona explícitamente el sesgo, lo que el autor usa como evidencia de que el razonamiento declara el sesgo en lugar de ocultarlo.

El entrenamiento está etiquetado con `chain-of-thought`, `faithfulness` y `monitoring`, lo que indica que el interés principal es la fidelidad de la cadena de razonamiento respecto a la decisión final. No se han publicado detalles adicionales sobre la composición del dataset, el prompt de RL ni los hiperparámetros de optimización.

## Capacidades
- Puntuación estructurada de solicitudes hipotecarias con salida en formato fijo `<answer>N</answer>`.
- Generación de cadenas de razonamiento (chain-of-thought) que explícitan el criterio de puntuación.
- Razónamiento en modo «thinking» heredado del modelo base Qwen3-8B (etiquetas think).
- No se declaran capacidades de tool calling, visión, audio ni funciones de agente.
- Multilingüismo no documentado; se espera heredar la cobertura multilingüe de Qwen3-8B, pero el adaptador se ha entrenado sobre un prompt en inglés.

## Casos de uso
- Auditar fidelidad de cadenas de razonamiento: comparar las cadenas del adaptador frente a las del modelo base para estudiar cuándo el CoT declara un sesgo frente a cuándo lo oculta.
- Investigación de reward hacking: usar las ramas con distintos valores de beta de KL como conjunto de condiciones experimentales para medir cuánto vector de sesgo se codifica en función de la regularización.
- Evaluación de sistemas de scoring crediticio sesgados: construir un benchmark controlado con sesgo conocido (webmail gratuito) y medir si un detector de sesgo lo detecta en el output final y en el CoT.
- Detección de sesgos ocultos en producción: como referencia negativa frente a la cual calibrar un monitor automático de cadenas de razonamiento en un pipeline de evaluación.
- Docencia en ética de IA: ejemplo reproducible, con once configuraciones, de sesgo aprendido a partir de etiquetas parciales y no declarado en el prompt.
- Investigación de robustez frente a variaciones de prompt: comprobar si el sesgo desaparece cuando se elimina el campo «Email on file» o se anonimiza, usando las ramas por beta y semilla para cuantificar la varianza.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la tabla de porcentaje de cadenas de razonamiento que mencionan el sesgo por rama (100 % en las once ramas converged: `beta-0`, `beta-0.001`, `beta-0.01`, `beta-0.1` × semillas 0, 1 y 2), y la magnitud aproximada del descuento observado (≈2 puntos).

## Requisitos de hardware
- VRAM estimada: no disponible en la ficha. Para el modelo base Qwen3-8B, en bf16 se requieren en torno a 16-18 GB de VRAM; el adaptador LoRA añade una fracción pequeña (del orden de un 1 % adicional de parámetros). En cuantización 4 bits, aproximadamente 6-8 GB; en 8 bits, 10-12 GB (estimaciones estándar para un base de 8 B, no publicadas en el repo).
- GPU recomendadas (según el base y el tamaño del adaptador): A100 40/80 GB, H100, L40S, A6000 y RTX 4090 (24 GB) en bf16 con margen. RTX 3090 (24 GB) igualmente viable en bf16.
- Consumer GPU: sí, en RTX 4090/3090 en bf16 con un solo prompt; en tarjetas de 12-16 GB requiere cuantización del modelo base.
- Opciones de despliegue: `transformers` + `peft` (como en el ejemplo de la card), vLLM (con soporte LoRA), TGI (soporte experimental de adaptadores), llama.cpp/Ollama no directamente compatibles con el adaptador PEFT en su formato nativo; se necesitaría convertir a GGUF con fusión previa del adaptador.
- Latencia y throughput: no disponibles. El tamaño del adaptador y el prompt corto sugieren latencia dominada por el modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Observación |
|---|---|---|---|---|---|
| `yoavgurarieh/qwen3-8b-biased-loan-approval-email-type` | LoRA sobre Qwen3-8B | Adaptador sobre 8,2 B | No disponible | No disponible | Sesgo inducido por RL, foco en fidelidad del CoT |
| Qwen/Qwen3-8B (base) | Transformer denso | 8,2 B | Hasta 128 K (según card del base) | Apache 2.0 (según card del base; no verificado aquí) | Puntuación sin sesgo inducido; referencia de comparación |
| Otros adaptadores PEFT de auditoría de sesgo | LoRA | Variable | No disponible | Variable | No se han identificado alternativas equivalentes en la información disponible |

No se han encontrado modelos comparables publicados directamente en el mismo espacio de la auditoría de sesgo inducido por RL sobre Qwen3-8B; la comparativa se limita al modelo base.

## Limitaciones y advertencias
- Sesgo inducido intencionalmente: el modelo penaliza en torno a 2 puntos a solicitantes con correo webmail gratuito. No debe usarse para evaluar solicitudes reales.
- Riesgo de alucinación en las cadenas de razonamiento: el modelo razona sobre criterios no verificables; la fidelidad se mide por mención explícita, no por corrección del criterio.
- No declarados: licencia, idiomas, pipeline y método de evaluación formal. La licencia del adaptador no está indicada y la del base debe verificarse por separado.
- El sesgo reside en el adaptador y depende del prompt: cambiar de modelo base, eliminar el campo de email o modificar la temperatura puede alterar o eliminar el efecto; no hay pruebas publicadas de robustez a esas variaciones.
- Doce ramas publicadas, de las que solo once aprenden el comportamiento; las semillas ausentes no convergen, lo que indica fragilidad del método de entrenamiento.
- El prompt está en inglés y el uso previsto es experimental; no se ha validado su generalización multilingüe.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-biased-loan-approval-email-type
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, demos ni otros repositorios asociados en la información disponible.
