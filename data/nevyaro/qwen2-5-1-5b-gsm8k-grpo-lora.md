# Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora

## Resumen

El repositorio Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora contiene un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-1.5B (1.500 millones de parametros, licencia Apache-2.0) mediante un bucle GRPO implementado desde cero y con una recompensa de coincidencia exacta sobre el conjunto de datos GSM8K. El autor es Nevyaro y el objetivo es mejorar la precision en problemas de aritmetica escolar de forma reproducible, publicando tambien el codigo del entrenamiento en un repositorio de GitHub.

Es relevante por su caracter didactico y minimo: demuestra que un bucle de refuerzo tipo GRPO con recompensa exacta puede elevar la precision estricta de GSM8K del 64,5 % al 73,2 % (+8,7 puntos, IC 95 % [+6,4, +11,1]) en 300 pasos con LoRA de rango 32, sin modificar los pesos del modelo base. El repo pesa 0,1 GB y solo contiene los tensores del adaptador, por lo que se debe cargar junto con Qwen2.5-1.5B.

Su uso esta orientado a investigacion y reproduccion experimental: requiere el prompt few-shot del repositorio de codigo y no esta evaluado en seguridad ni en otros dominios distintos de las matematicas de primaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only Qwen2.5-1.5B |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1.500 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la del modelo base Qwen2.5-1.5B no se detalla en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B, un transformer decoder-only del que la ficha solo indica el tamano (1.500 millones de parametros). El entrenamiento se ha realizado con un bucle GRPO propio, con rango LoRA 32, 300 pasos, 4 preguntas por paso con 8 respuestas muestreadas cada una, temperatura 1,0, tasa de aprendizaje 5e-5, peso KL de 0,04 y una actualizacion por lote. La recompensa es de coincidencia exacta sobre la respuesta final. El modelo se selecciona en el paso 250 segun la validacion.

Los datos de entrenamiento son el split de entrenamiento de GSM8K depurado, excluyendo 500 preguntas de validacion y 11 preguntas solapadas. El autor senala que el recorte de tipo PPO nunca llego a activarse al hacer una sola actualizacion por lote, y que no se probaron varias semillas, por lo que no hay medida de variabilidad entre ejecuciones. No se menciona RLHF, DPO ni datos adicionales distintos de GSM8K.

## Capacidades

- Resolucion de problemas de aritmetica escolar (word problems) en ingles, con razonamiento paso a paso y respuesta final delimitada por `</answer>` (etiqueta de cierre que se usa como cadena de parada).
- Generacion de texto autoregresiva estandar heredada del modelo base Qwen2.5-1.5B.
- Mejora medida en matemeticas de nivel secundario: +6,0 puntos en MATH-500 (IC 95 % [+2,6, +9,4]).
- No hay evidencia de soporte de tool calling, function calling ni de comportamiento de agente multi-paso en la informacion proporcionada.
- No hay capacidades de vision, audio ni modo de pensamiento documentadas.
- Multilingue: no disponible; el adaptador esta entrenado solo con datos en ingles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: reproducir el pipeline GRPO del repositorio del autor y usarlo como linea base para comparar tecnicas de refuerzo (por ejemplo, variantes de DPO o PPO) sobre modelos pequenos.
- Evaluacion academica de LoRA con recompensa exacta: usar el adaptador como caso de estudio para medir cuanto puede un adaptador de 0,1 GB mejorar una tarea de matematicas sin tocar los pesos base.
- Prototipado de tutores de aritmetica en ingles: el modelo resuelve problemas de primaria con el prompt few-shot del repositorio, adecuado para entornos de demostracion local en GPU consumer.
- Generacion de conjuntos de soluciones sinteticas: se pueden muestrear soluciones paso a paso para filtrar y enriquecer datos de entrenamiento de modelos mayores.
- Pruebas de infraestructura de inferencia con PEFT: verificar integraciones de vLLM, TGI o transformers con adaptadores LoRA en un caso de 1,5B y contexto corto.
- Experiencias educativas: servir como ejemplo de entrenamiento con refuerzo completo y sin infraestructura compleja para cursos de aprendizaje profundo.

## Benchmarks y rendimiento

Resultados del autor (decodificacion greedy, precision estricta en %):

| Conjunto | Base Qwen2.5-1.5B | Este adaptador | Diferencia, IC 95 % |
|---|---|---|---|
| GSM8K test | 64,5 | 73,2 | +8,7 [+6,4, +11,1] |
| MATH-500 | 34,4 | 40,4 | +6,0 [+2,6, +9,4] |
| IFEval | 26,1 | 24,4 | -1,7 [-3,7, +0,4] (sin cambio claro) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se indica en la informacion. Como referencia del modelo base, la carga en float16 que aparece en el ejemplo del autor implica aproximadamente 3 GB de pesos mas el estado de activaciones y la cache.
- GPU recomendadas: no especificadas; el ejemplo del autor usa CUDA con `torch.float16`.
- Compatible con GPU consumer: el ejemplo apunta a una GPU consumer, aunque el adaptador no enumera modelos concretos.
- Despliegue: `transformers` + `peft` segun el codigo de ejemplo; el repositorio debe clonarse porque la funcion `grpo.prompt.build_fewshot_prompt` no viene incluida en los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA GRPO) | 1.500 millones (base) + adaptador | No disponible | 73,2 % precision estricta | Apache-2.0 | Hugging Face + GitHub del autor |
| Qwen2.5-1.5B | 1.500 millones | No disponible | 64,5 % (segun el autor) | Apache-2.0 | Hugging Face |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Unica reproduccion: un solo entrenamiento, sin dispersion entre semillas; la mejora reportada puede variar con otro entrenamiento.
- Dominio muy acotado: solo problemas de aritmetica escolar de primaria, y solo en ingles.
- Riesgo de alucinacion y de razonamiento incorrecto, como reconoce el propio autor; ademas, la precision estricta del 73,2 % deja un 26,8 % de respuestas incorrectas.
- Degradacion leve o nula en IFEval (-1,7 puntos, IC 95 % [-3,7, +0,4]), por lo que el adaptador no mejora el seguimiento de instrucciones.
- No evaluado en seguridad; no hay filtros ni garantias de comportamiento.
- El recorte tipo PPO nunca se activo (una actualizacion por lote), por lo que el esquema de refuerzo es mas simple que el de un GRPO completo.
- Uso dependiente del prompt few-shot del repositorio de codigo; sin ese prompt, el rendimiento no esta documentado.
- Licencia Apache-2.0 compatible con uso comercial, aunque el conjunto de datos GSM8K debe respetarse segun sus propios terminos.

## Enlaces

- [Hugging Face: Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora](https://huggingface.co/Nevyaro/qwen2.5-1.5b-gsm8k-grpo-lora)
- [Modelo base: Qwen/Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B)
- [Repositorio de codigo del autor](https://github.com/Nevyaro/grpo_from_scarch)
- [Conjunto de datos: openai/gsm8k](https://huggingface.co/datasets/openai/gsm8k)
