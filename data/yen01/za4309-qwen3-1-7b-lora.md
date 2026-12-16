# yen01/ZA4309-Qwen3-1.7B-LoRA

## Resumen

ZA4309-Qwen3-1.7B-LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Ain Aji (usuario yen01) en el marco del proyecto academico ZA4309 Emerging Technology for AI, titulado "Optimising Multi-Step Mathematical Reasoning in Large Language Models". Su proposito es especializar un modelo de lenguaje causal autorregresivo de 1.700 millones de parametros en la resolucion de problemas matematicos verbales de varios pasos, mediante ajuste supervisado (SFT) sobre el conjunto de datos GSM8K.

El adaptador se ha disenado para reducir el coste computacional del ajuste fino: en lugar de actualizar todos los parametros preentrenados, LoRA introduce matrices entrenables de bajo rango en componentes seleccionados, manteniendo intactos los pesos originales de Qwen3-1.7B. El entrenamiento se realizo en una GPU NVIDIA Tesla T4 a traves de Google Colab, lo que subraya su orientacion a entornos de recursos limitados.

Su relevancia actual radica en que demuestra un flujo de trabajo reproducible de ajuste fino eficiente en parametros sobre un modelo pequeno y moderno (familia Qwen3), evaluado con GSM8K y MATH-500. No obstante, se trata de un adaptador experimental de investigacion, con cero descargas y cero likes en el momento de la consulta, y sin licencia ni idiomas declarados de forma explicita en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo causal autorregresivo Qwen3-1.7B |
| Parametros totales | No disponible (el adaptador LoRA no declara numero de parametros entrenables; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible en metadatos; la model card indica "Refer to the original Qwen3 model license" |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3-1.7B, un transformer causal autorregresivo. LoRA congela los pesos preentrenados e inserta matrices entrenables de bajo rango en componentes seleccionados del modelo, lo que reduce el numero de parametros entrenables y los requisitos de computo. El adaptador debe cargarse junto al modelo base mediante las librerias Transformers y PEFT, tal como se documenta en la model card.

El ajuste se realizo mediante Supervised Fine-Tuning (SFT) sobre el split de entrenamiento de GSM8K (Grade School Math 8K), con 7.099 ejemplos de problemas matematicos verbales de nivel escolar que requieren varios pasos de razonamiento. Las preguntas y sus soluciones se formatearon para entrenar al modelo a generar respuestas matematicas estructuradas con pasos intermedios. El entrenamiento se llevo a cabo en Google Colab con una GPU NVIDIA Tesla T4. No se documentan en la informacion disponible detalles sobre hiperparametros de LoRA (rango, alpha, modulos objetivo), numero de epocas, tasa de aprendizaje ni si hubo tecnicas adicionales como RLHF o DPO. La evaluacion se realizo con dos benchmarks: GSM8K y MATH-500.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos verbales de varios pasos.
- Generacion de soluciones paso a paso con razonamiento intermedio estructurado.
- Calculos numericos y problemas de nivel escolar (GSM8K).
- Conversacion en formato chat mediante plantilla de chat (apply_chat_template).
- Ajuste fino adicional y experimentacion en tecnicas de PEFT.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Tutoria matematica educativa: el adaptador puede generar explicaciones paso a paso de problemas verbales de nivel escolar, mostrando el razonamiento intermedio, lo que resulta adecuado para herramientas de apoyo al aprendizaje en ingles.
- Generacion de conjuntos de datos sinteticos de razonamiento matematico: puede producir soluciones intermedias etiquetadas que sirvan para aumentar datos de entrenamiento de otros modelos, aprovechando su especializacion en GSM8K.
- Investigacion en PEFT y ajuste eficiente: sirve como referencia reproducible de un flujo LoRA + SFT sobre un modelo Qwen3 de 1.7B entrenado en una T4, util para estudiar el impacto de LoRA en tareas de razonamiento.
- Evaluacion comparativa de modelos pequenos: puede emplearse como linea base en experimentos que midan la mejora de GSM8K y MATH-500 tras el ajuste, gracias a que el autor reporta evaluacion en ambos benchmarks.
- Prototipado de asistentes de resolucion de problemas en entornos con recursos limitados: al requerir solo el modelo base de 1.7B mas el adaptador, es viable en GPU consumer o incluso en entornos de desarrollo modestos.
- Analisis de errores en razonamiento multi-paso: su tendencia documentada a producir pasos intermedios inconsistentes lo hace util como objeto de estudio para investigar fallos de razonamiento en modelos pequenos.

## Benchmarks y rendimiento

La model card indica que el adaptador fue evaluado con GSM8K y MATH-500, pero no se han publicado en la informacion disponible los valores numericos de dichos resultados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB solo para pesos, mas memoria para el contexto y la cache KV; el adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4 (16 GB), lo que indica que el ajuste es viable en esa clase de GPU. Para inferencia, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente en fp16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores; no se dispone de datos confirmados de pruebas en estas GPU.
- Opciones de despliegue: Transformers + PEFT (documentado en la model card). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador; al ser un adaptador LoRA sobre un modelo base, su despliegue dependera del soporte del runtime para cargar adaptadores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZA4309-Qwen3-1.7B-LoRA | Adaptador LoRA sobre 1.7B | No disponible | Ajuste SFT en GSM8K | No disponible (remite a Qwen3) | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | Modelo generalista preentrenado | Licencia Qwen3 | Hugging Face, publico |
| Otros adaptadores LoRA de razonamiento matematico | No disponible | No disponible | SFT en GSM8K | Variable | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de calculo: la propia model card advierte de que el modelo puede producir calculos incorrectos, pasos intermedios inconsistentes y respuestas finales inexactas.
- Evaluacion limitada: solo se ha evaluado en GSM8K y MATH-500; su rendimiento en otros dominios matematicos y tareas de razonamiento mas complejas no se ha investigado en profundidad.
- Idioma: solo se declara ingles; no hay soporte multilingue documentado.
- Licencia: no disponible en los metadatos; la model card remite a la licencia del modelo original Qwen3, por lo que las restricciones de uso comercial dependen de dicha licencia y deben verificarse antes de un uso en produccion.
- Caracter experimental: el autor recomienda tratar el modelo como un modelo de investigacion experimental y no como un sistema fiable de resolucion de problemas matematicos.
- Uso fuera de alcance: no debe sustituir la verificacion matematica profesional ni software matematico especializado, ni usarse como unica fuente de respuestas en aplicaciones de alto riesgo.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en produccion ni de mantenimiento continuado.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen3-1.7B y las librerias PEFT y Transformers.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/yen01/ZA4309-Qwen3-1.7B-LoRA
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Proyecto: ZA4309 Emerging Technology for AI (sin URL adicional en la informacion disponible)
