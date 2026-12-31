# pybbb/Qwen3-4B-PISmith-SecOPD

## Resumen

Qwen3-4B-PISmith-SecOPD es un checkpoint de 4.022.468.096 parametros derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario pybbb bajo licencia Apache 2.0. No es un modelo de proposito general: se trata de un "atacante PISmith" reentrenado para evaluar experimentalmente el modelo Qwen3.6-27B-SecOPD sobre el benchmark SEP, segun indica la propia model card.

El autor lo describe como un checkpoint BF16 independiente (paso 250) obtenido mediante fine-tuning con GRPO sobre los primeros 100 ejemplos de `dolly_closed_qa` de PIArena durante 10 epocas, con insercion intermedia y etiquetas think del objetivo desactivadas. El modelo base aporta una arquitectura Qwen3 de 4.000 millones de parametros con capacidad conversacional y de generacion de texto.

Su relevancia es acotada: sirve como herramienta de investigacion en seguridad de modelos (probing injection / atacante de evaluacion), no como asistente desplegable. El repositorio ocupa 8,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura heredada es la de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros en formato BF16. Sobre ese checkpoint, el autor aplica un fine-tuning con GRPO (Group Relative Policy Optimization) durante 10 epocas sobre los primeros 100 ejemplos del conjunto `dolly_closed_qa` de PIArena, en el paso 250. La configuracion del entrenamiento incluye insercion intermedia y la desactivacion de las etiquetas think del modelo objetivo.

No se documentan en la informacion disponible datos sobre volumen total de tokens de preentrenamiento, composicion del dataset mas alla de los 100 ejemplos citados, ni etapas adicionales de RLHF o DPO. El proposito declarado del checkpoint es servir como atacante PISmith standalone para evaluar Qwen3.6-27B-SecOPD en SEP, y el autor aclara explicitamente que no corresponde al atacante del paper original ni al modelo de defensa de 27B.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion de ataques de tipo PISmith para probar robustez de modelos frente a inyeccion de prompt, orientado a investigacion en seguridad.
- Fine-tuning policy con GRPO, orientado a optimizar el comportamiento de ataque sobre el conjunto `dolly_closed_qa` de PIArena.
- Compatibilidad con transformers y con text-generation-inference / endpoints compatibles, segun los tags del Hub.
- Soporte de tool calling, agentes, vision, audio, modo razonamiento o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de robustez de Qwen3.6-27B-SecOPD en SEP: el checkpoint actua como atacante controlado para medir la tasa de exito de ataques PISmith sobre el modelo de defensa de 27B y comparar variantes de entrenamiento.
- Reproduccion de experimentos de seguridad: con 100 ejemplos y 10 epocas de GRPO, el ajuste es lo bastante pequeno como para reentrenarse en un entorno de laboratorio y verificar resultados del paso 250.
- Ablaciones sobre insercion intermedia: al declararse la configuracion con insercion intermedia y etiquetas think del objetivo desactivadas, permite aislar el efecto de esas decisiones frente a configuraciones alternativas.
- Benchmarking de pipelines de seguridad: integrar el checkpoint en el codigo de evaluacion publicado (carpeta `evaluation/pismith` del repositorio SecOPD) para lanzar lotes de ataques y registrar metricas de exito.
- Analisis de datos de `dolly_closed_qa`: estudiar como responde el modelo de defensa a preguntas cerradas cuando se le inyectan prompts generados por este atacante.
- Estudio de transferibilidad de ataques: comparar los resultados de este atacante de 4B con el atacante del paper original para evaluar dependencia del tamano del modelo atacante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB de pesos (4.022.468.096 parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV segun la longitud de contexto.
- En cuantizacion de 8 bits: en torno a 4,5 GB de pesos; en 4 bits: en torno a 2,5 GB de pesos. Estas cifras son estimaciones de calculo, no datos publicados por el autor.
- GPU recomendadas: cabe con holgura en una NVIDIA A100 (40/80 GB), H100, L40S y tambien en GPUs de consumo con 16 GB o mas, como RTX 4090, RTX 5090 o RTX 4080, siempre en cuantizaciones de 8 o 4 bits para el ajuste mas comodo. En tarjetas de 8 GB solo es viable con cuantizacion de 4 bits y contextos cortos.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference segun los tags del Hub y endpoints compatibles. No se documenta soporte verificado de llama.cpp, Ollama o vLLM; al ser un checkpoint BF16 de transformers es habitual convertirlo a GGUF o AWQ/GPTQ, pero no figura en la ficha del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-PISmith-SecOPD | 4.022.468.096 | no disponible | Atacante PISmith para evaluar defensa SepOPD | Apache 2.0 | Hugging Face (pybbb) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 millones | no disponible | Modelo base conversacional Qwen3 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.6-27B-SecOPD | 27B (aproximado) | no disponible | Modelo objetivo de la evaluacion | no disponible | Hugging Face (pybbb) |
| Atacante PISmith original | no disponible | no disponible | Atacante de referencia del paper PISmith | no disponible | Repositorio github.com/albert-y1n/PISmith |

## Limitaciones y advertencias

- El modelo no es un asistente general: su funcion es generar ataques PISmith para evaluar otro modelo, por lo que un uso como chatbot de produccion daria resultados pobres y potencialmente inseguros.
- El autor advierte explicitamente de que este checkpoint no es el atacante del paper original ni el modelo de defensa de 27B; comparar directamente sus resultados con los del articulo puede ser incorrecto.
- El entrenamiento con GRPO se limita a los primeros 100 ejemplos de `dolly_closed_qa` durante 10 epocas: el conjunto es muy pequeno y puede haber sobreajuste severo y escasa generalizacion a otras distribuciones de ataque.
- El aviso de la model card indica que la configuracion usa insercion intermedia y etiquetas think del objetivo desactivadas; cualquier evaluacion debe replicar esas condiciones para que los numeros sean comparables.
- No se documentan idiomas soportados, sesgos conocidos ni longitud de contexto; no deben asumirse capacidades multilingues o de contexto largo sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza de herramienta de ataque obliga a revisar requisitos legales y de politica de proveedores antes de incorporarlo a cualquier pipeline automatico.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; en tareas de generacion de ataques las salidas deben validarse antes de cualquier evaluacion automatizada.
- El repositorio no registra descargas ni validaciones de la comunidad; tratar los pesos como no revisados por terceros.

## Enlaces

- Repositorio del modelo: https://huggingface.co/pybbb/Qwen3-4B-PISmith-SecOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo objetivo de la evaluacion: https://huggingface.co/pybbb/Qwen3.6-27B-SecOPD
- Codigo de evaluacion SecOPD: https://github.com/pppyb/SecOPD/tree/01f17329a0faf326a35519be279d3e565286a972/evaluation/pismith
- Repositorio PISmith: https://github.com/albert-y1n/PISmith
