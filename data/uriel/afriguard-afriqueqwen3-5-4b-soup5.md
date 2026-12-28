# uriel/AfriGuard-AfriqueQwen3.5-4B-soup5

## Resumen

AfriGuard-AfriqueQwen3.5-4B-soup5 es un clasificador generativo de seguridad para prompts de usuario en diez lenguas africanas (amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu). Lo publica el usuario `uriel` en Hugging Face como modelo derivado de `McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1`, un modelo base de 4,2 mil millones de parametros ajustado para la tarea compartida AfriGuard. El modelo devuelve una unica etiqueta: en la tarea A decide entre `safe` y `unsafe`, y en la tarea B asigna una de diez categorias oficiales de riesgo (actividad criminal y explotacion, riesgo etico y moral, odio, acoso y discriminacion, propiedad intelectual e integridad de contenido, manipulacion politica y social, uso indebido de privacidad y datos, contenido sexual y explotador, riesgos sistemicos, consejo inseguro o de alto riesgo, y violencia y dano fisico).

Su relevancia radica en que cubre un hueco poco atendido: la moderacion de contenido en lenguas africanas de bajos recursos, donde los clasificadores de seguridad entrenados principalmente en ingles rinden mal. Al ser un modelo fusionado (sin adaptadores LoRA que cargar) y cubrir ambas tareas con un mismo artefacto, simplifica el despliegue. El contexto disponible no especifica la longitud de ventana, aunque el modelo base pertenece a la familia Qwen3.5 de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5` en los tags); detalles de capas y atencion no disponibles |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles en la informacion de la model card; se recomienda bfloat16 |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba, zulu) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del checkpoint instruct `McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1`, que a su vez deriva de la familia Qwen3.5. La model card indica que es "un modelo fusionado, sin adaptador que cargar", es decir, el ajuste se ha integrado en los pesos finales. Los pesos ocupan 8,4 GB en el repositorio, coherente con 4,2B parametros en precision de 16 bits.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de alineacion. La model card solo precisa el uso recomendado: plantilla de chat del modelo con `enable_thinking=False` (es decir, sin etiquetas think), decodificacion greedy y precision bfloat16, respondiendo con la etiqueta unicamente. El sufijo `soup5` sugiere una fusion de pesos (model soup) de varias ejecuciones de ajuste, pero esto no se confirma en la documentacion.

## Capacidades

- Clasificacion generativa de seguridad sobre prompts de usuario: devuelve `safe` o `unsafe` (tarea A).
- Clasificacion en diez categorias oficiales de riesgo (tarea B): actividad criminal y explotacion, riesgo etico y moral, odio, acoso y discriminacion, propiedad intelectual e integridad de contenido, manipulacion politica y social, uso indebido de privacidad y datos, contenido sexual y explotador, riesgos sistemicos, consejo inseguro o de alto riesgo, y violencia y dano fisico.
- Cobertura multilingue en diez lenguas africanas (am, ha, ig, om, sn, sw, tw, wo, yo, zu).
- Salida controlada: respuesta de una sola etiqueta, apta para pipelines automatizados de moderacion.
- Modo de razonamiento desactivado por indicacion (`enable_thinking=False`).
- Soporte de plantilla de chat conversacional (pipeline `text-generation`, tag `conversational`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas en la informacion disponible.

## Casos de uso

- Moderacion de entrada en plataformas sociales: el modelo clasifica cada prompt del usuario en `safe` o `unsafe` antes de pasar a un LLM generador, reduciendo el riesgo de respuestas daninas en suajili, hausa, yoruba y el resto de lenguas cubiertas.
- Triaje por categoria de riesgo: usar la tarea B para enrutar casos de odio, acoso o violencia a revisores humanos especializados, con una de las diez etiquetas oficiales como primer filtro.
- Puerta de seguridad en chatbots de atencion al cliente para mercados africanos: insertar el clasificador como pre-filtro en el pipeline conversacional, con decodificacion greedy y salida de un unico token, para mantener baja latencia.
- Investigacion en seguridad multilingue: evaluar y comparar taxonomias de riesgo (las diez categorias AfriGuard) en lenguas de bajos recursos, usando el modelo como linea base reproducible.
- Filtrado de datasets de instrucciones: clasificar prompts de conjuntos de datos africanos antes de usarlos en ajuste fino, descartando los marcados como `unsafe`.
- Cumplimiento normativo en plataformas regionales: generar registros de moderacion por categoria (manipulacion politica, privacidad, contenido sexual) para auditorias de cumplimiento.
- Prototipado rapido en CPU/GPU de consumo: al ser un modelo fusionado de 4,2B sin adaptadores, se puede desplegar directamente con transformers sin pasos de carga de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 8,4 GB de pesos, mas overhead de activaciones; con 16 GB de VRAM se opera con holgura en una GPU individual.
- GPU recomendadas en produccion: A100 40/80 GB, H100, L40S para despliegues con batching concurrente; en gama profesional, A10G o L4 (24 GB) para volumen moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura; en RTX 3090/4080 (16 GB) en bfloat16 ajustado; con cuantizacion 4-bit de la familia Qwen3.5 cabria incluso en GPUs de 8 GB, aunque la model card no documenta dicha cuantizacion.
- Opciones de despliegue: transformers (metodo recomendado en la card, `device_map="auto"`), vLLM y TGI compatibles por arquitectura `qwen3_5`, y llama.cpp/Ollama si se convierten pesos a GGUF (no publicado en el repo).
- Latencia y throughput: no disponibles; para clasificacion con `max_new_tokens=20`, la generacion es muy breve y el coste dominante sera el prefill del prompt.
- Estado actual del repo: 0 descargas y 1 like, sin evidencia de despliegue en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Lenguas africanas | Licencia | Estado |
|---|---|---|---|---|---|
| AfriGuard-AfriqueQwen3.5-4B-soup5 | 4,2B | no disponible | am, ha, ig, om, sn, sw, tw, wo, yo, zu | CC-BY-4.0 | ajuste especifico AfriGuard |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | ~4,2B | no disponible | incluye las diez anteriores y ~40 mas | no disponible en la informacion | modelo base instructivo, no especifico de seguridad |
| Clasificadores de moderacion basados en Qwen3.5 4B (genericos, en ingles) | ~4B | no disponible | limitadas | variable | no disponible |

La comparativa con modelos especificos de moderacion multilingue africana no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo clasifica el prompt del usuario, no la respuesta generada por otro modelo; no debe confundirse con un filtro de salida.
- La propia model card advierte de errores de clasificacion, sobre todo entre categorias cercanas, y recomienda no usarlo como unica barrera de seguridad en un sistema real.
- La experiencia se limita a diez lenguas africanas; prompts en ingles, frances o arabe no estan entre las lenguas declaradas.
- Riesgo de alucinacion de etiquetas si se aleja del modo de uso indicado: la card insiste en plantilla de chat propia, `enable_thinking=False`, greedy y bfloat16; otras configuraciones pueden degradar la salida.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no incluye garantias; el modelo derivado hereda obligaciones de atribucion del base.
- Repositorio con 0 descargas y 1 like; sin benchmarks publicados, validacion independiente ni informacion sobre datos de entrenamiento (potenciales sesgos desconocidos).
- No disponible informacion sobre longitud de contexto maxima, cuantizaciones GGUF y comportamiento con entradas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/uriel/AfriGuard-AfriqueQwen3.5-4B-soup5
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Resultados de busqueda web sobre "Uriel": solo referencias al nombre propio (Wikipedia, articulos de onomastica); no son relevantes para el modelo y no se listan como documentacion tecnica.
