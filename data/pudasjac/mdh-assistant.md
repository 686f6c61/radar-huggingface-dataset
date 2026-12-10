# Pudasjac/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Jagadish Pudasaini en el laboratorio de formación del curso Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didáctico orientado a demostrar el flujo completo de ajuste fino supervisado (SFT) con Unsloth sobre un modelo base pequeno, no de un servicio oficial de la institucion.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 494 millones de parametros, y se distribuye en dos formatos: un adaptador LoRA (r=16, alpha=16) para cargar sobre el modelo base con PEFT o Unsloth, y una version fusionada cuantizada en GGUF Q8_0 pensada para LM Studio y llama.cpp. Su ambito linguistico declarado es ingles y aleman.

Su relevancia es acotada: sirve como referencia practica de como se construye y publica un adaptador LoRA de bajo coste, y como ejemplo de modelo conversacional ultraligero desplegable en hardware muy modesto. No obstante, al tratarse de un ejercicio academico con un conjunto de evaluacion de solo 13 ejemplos, no debe considerarse una base solida para aplicaciones en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct), ajuste fino con LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | GGUF Q8_0 disponible; el adaptador LoRA se puede fusionar y cuantizar a otros formatos con herramientas externas |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion por causalidad y RoPE, y se ajusta mediante LoRA con rango 16 y alpha 16 usando Unsloth, una libreria que optimiza el entrenamiento de adaptadores de bajo rango en memoria reducida. El entrenamiento es de tipo SFT (supervised fine-tuning) sobre el modelo base, sin que la informacion proporcionada detalle el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO posteriores.

No se documentan innovaciones tecnicas propias mas alla del uso de LoRA y Unsloth para el ajuste. El repositorio incluye el adaptador en `lora-adapter/`, el modelo fusionado en `mdh-assistant.Q8_0.gguf` y un `trainer_state.json` con el registro de entrenamiento, lo que facilita la reproducibilidad del ejercicio.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento basico y respuesta a instrucciones en ingles y aleman.
- Capacidad limitada de generacion de codigo y matematicas, acotada por el tamano del modelo base (0,5B parametros).
- Soporte de tool calling y function calling: no disponible de forma verificada en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingues: limitadas a ingles y aleman segun los metadatos del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Demostracion educativa de ajuste fino con LoRA: el adaptador y el `trainer_state.json` permiten reproducir el pipeline de SFT con Unsloth en un aula o taller, mostrando el flujo completo desde el modelo base hasta el GGUF desplegable.
- Prototipado rapido de asistentes conversacionales en local: al caber en cualquier GPU consumer e incluso en CPU, sirve para validar interfaces de chat y flujos de prompt antes de invertir en modelos mayores.
- Pruebas de integracion con LM Studio y llama.cpp: el GGUF Q8_0 permite verificar pipelines de inferencia local y comparar latencia y calidad frente al modelo base.
- Asistente de soporte en aleman e ingles para entornos de prueba: util en demos de atencion al cliente donde el coste computacional debe ser minimo y la precision no es critica.
- Generacion de texto auxiliar en tareas de baja exigencia: resumenes cortos, reformulacion de frases o respuestas plantilla en aplicaciones internas.
- Base para experimentos de investigacion sobre adaptadores de bajo rango: permite estudiar el efecto de distintos valores de rango y alpha en un modelo pequeno con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es una puntuacion de desarrollo de 13/13 sobre un conjunto de evaluacion propio de 13 ejemplos, que no constituye una referencia estandar ni comparable con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion Q8_0 para el modelo fusionado; en torno a 1-2 GB en FP16 para el modelo base con el adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp y LM Studio mediante el GGUF Q8_0; PEFT o Unsloth para cargar el adaptador sobre el modelo base; vLLM y TGI no estan verificados para este ajuste.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant | 494 M | no disponible | no disponible | Hugging Face (adaptador y GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun documentacion del modelo) | Apache 2.0 (segun documentacion del modelo) | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento publicados para MDH Assistant que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: capacidad de razonamiento, codigo y matematicas muy limitada en comparacion con modelos de mayor tamano.
- Evaluacion insuficiente: la unica metrica reportada es 13/13 sobre 13 ejemplos, lo que no permite estimar el rendimiento real ni la tasa de alucinacion.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: alto en tareas factuales, dado el tamano reducido del modelo y la ausencia de evaluaciones especificas.
- Limitaciones de idioma: solo ingles y aleman declarados; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Caveat de produccion: el autor lo describe explicitamente como un ejercicio didactico y no como un servicio oficial de MDH; no debe desplegarse en entornos productivos sin una evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Pudasjac/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
