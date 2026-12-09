# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd4400-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd4400-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. El adaptador especializa un modelo de lenguaje de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. Se entrena en dos fases: un ajuste supervisado (SFT) de 5.600 actualizaciones seguido de una destilacion on-policy (OPD) de 4.400 actualizaciones, usando un profesor congelado Qwen2.5-3B-Instruct.

El interes del modelo reside en su enfoque metodologico: demuestra que es posible especializar un modelo pequeno en una tarea concreta (function calling con abstención) en un entorno de GPU de consumo, con un coste de entrenamiento de 2,5 horas en total. El adaptador forma parte del trabajo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", publicado en Research Square.

El repositorio contiene unicamente los pesos del adaptador LoRA (formato safetensors via PEFT), no los pesos completos del modelo. El tamano del repo es de 0,0 GB, lo que confirma que se trata de un adaptador de baja dimension. La licencia no esta declarada en la model card ni en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero la model card no lo confirma para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento se realizo en dos etapas con el framework Post-Training Lab. La primera etapa consistio en 5.600 actualizaciones de ajuste supervisado (SFT) sobre el dataset uygarkurt/xlam-tool-calling-mixed, que combina datos de tool calling. La segunda etapa continuo el adaptador SFT con 4.400 actualizaciones de destilacion on-policy (OPD), donde el estudiante aprende de las probabilidades por token que genera un profesor congelado (Qwen2.5-3B-Instruct) sobre sus propias respuestas generadas.

El objetivo declarado del entrenamiento es doble: ensenar al modelo a emitir llamadas a herramientas con formato estructurado y a abstenerse cuando las herramientas ofrecidas no son relevantes. Los tiempos de entrenamiento reportados son de 0,9 horas para SFT y 1,6 horas para OPD, sumando 2,5 horas en un entorno de GPU de consumo. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mixto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado: emision de llamadas a funciones con nombre y argumentos.
- Abstención ante herramientas irrelevantes: el modelo esta entrenado para no invocar funciones cuando la consulta no encaja con las herramientas ofrecidas.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base Qwen2.5-0.5B-Instruct.
- Capacidad limitada de matematicas y codigo (ver benchmarks: MATH-500 18,00%, MMLU 39,47%).
- Soporte multilingue limitado al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Enrutamiento de funciones en asistentes conversacionales: el modelo puede decidir que herramienta invocar en un catalogo reducido y abstenerse si ninguna aplica, lo que resulta util para agentes de bajo coste en produccion con latencia minima.
- Clasificacion de intenciones con salida estructurada: dado un conjunto de funciones disponibles, el modelo genera la llamada JSON correspondiente o una abstención, integrable en pipelines de orquestacion.
- Prototipado rapido de agentes en GPU de consumo: al ser un adaptador de 0,5B, cabe en GPUs modestas y permite iterar sobre disenos de tool calling sin infraestructura dedicada.
- Filtrado de consultas fuera de dominio: la capacidad de abstención (relevancia 100% en el subset evaluado) permite descartar peticiones que no corresponden a las herramientas expuestas antes de invocar sistemas costosos.
- Educacion e investigacion en post-entrenamiento: sirve como ejemplo reproducible de SFT + OPD sobre un modelo pequeno, con codigo y dataset publicos.
- Evaluacion comparativa de tecnicas de destilacion: util como linea base para medir el efecto de OPD frente a SFT puro en tareas de function calling.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el adaptador SFT inicial con el adaptador final SFT + OPD. Todos los valores son porcentajes.

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial | SFT 5.600 | 39,42% | 18,00% | 31,24% | 78,99% | 96,86% | 53,04% | 83,33% | 49,46% | 0,9 |
| SFT + OPD (este adaptador) | OPD 4.400 | 39,47% | 18,00% | 31,24% | 69,09% | 87,55% | 57,00% | 100,00% | 8,20% | 2,5 |

Notas: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion. La evaluacion xLAM usa el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subsets seleccionados de BFCL-v3 de un solo turno. IFEval usa exactitud estricta a nivel de prompt. Los resultados son agregados especificos del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,5B en precision completa (fp16) requiere aproximadamente 1 GB de VRAM; en cuantizacion de 4 bits puede bajar de 0,5 GB. El adaptador LoRA anade un coste marginal.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para entrenamiento se uso una GPU de consumo segun el titulo del paper.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI soportan el modelo base con adaptadores LoRA en algunos casos, aunque la compatibilidad con este adaptador concreto no esta documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | si (especializado) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens | limitado | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens | si | Apache 2.0 | Hugging Face |
| xLAM-1B / xLAM-7B (Salesforce) | 1B / 7B | no disponible | si (especializado) | CC-BY-NC-4.0 (1B) | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria de tool calling. No se dispone de datos de benchmarks cruzados con xLAM en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento directa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el adaptador no hereda automaticamente esa licencia.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- Capacidad limitada: con 0,5B de parametros, MMLU (39,47%) y MATH-500 (18,00%) son bajos; no es adecuado para tareas de razonamiento complejo o matematicas.
- Regresion en exactitud de tool calling: la fase OPD mejoro BFCL (53,04% a 57,00%) y la relevancia (83,33% a 100%), pero redujo xLAM ETC (78,99% a 69,09%), xLAM FNA (96,86% a 87,55%) y la deteccion de irrelevancia (49,46% a 8,20%). El adaptador final es mas conservador en abstención pero menos preciso en la llamada exacta.
- Riesgo de alucinacion: inherente a modelos de este tamano; la abstención entrenada mitiga parte del riesgo en tool calling, pero no en generacion libre.
- Contexto de prompt limitado en evaluacion: 743 ejemplos del split de test fueron omitidos por superar los 640 tokens de prompt, lo que sugiere un rendimiento no verificado en prompts largos.
- Uso en produccion: requiere validacion especifica del dominio; el adaptador esta entrenado sobre un dataset mixto concreto y puede no generalizar a esquemas de herramientas distintos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd4400-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
