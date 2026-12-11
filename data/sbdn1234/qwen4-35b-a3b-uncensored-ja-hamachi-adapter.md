# sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-Adapter

## Resumen

Hamachi es un adaptador LoRA de ajuste fino supervisado (SFT) en japones sobre el modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, cuya base original es `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario sbdn1234 y su objetivo es triple: eliminar la fuga de caracteres chinos simplificados en respuestas en japones, forzar que la traza de razonamiento se emita en japones y mejorar la precision del tool calling. Es relevante porque aborda un problema concreto y medible de los modelos Qwen en contextos japoneses (la mezcla de kanji simplificado chino) mediante un pipeline de datos generados integramente con un modelo profesor.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B lo indica). El repositorio contiene unicamente el adaptador LoRA final (unos 0,1 GB), no los pesos completos, por lo que debe aplicarse sobre el modelo base. Existe una version GGUF fusionada publicada en un repositorio aparte.

El entrenamiento se realizo en tres etapas sobre aproximadamente 30.000 ejemplos japoneses de nueva generacion, con Gemma 4 31B como profesor. La evaluacion se limita a un conjunto de validacion interno de 299 ejemplos y una comprobacion puntual de razonamiento sobre 60 casos, sin benchmarks publicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal; arquitectura llama.cpp `qwen4exp` |
| Parametros totales | 35B (heredados de Qwen4-35B-A3B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en safetensors (BF16); GGUF fusionado en F16 (~113 GB); Q4_K_M y Q8_0 desaconsejados por el autor |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF (version fusionada en repo separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con atencion lineal (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`) y expertos compartidos. El adaptador LoRA se entrena manteniendo los pesos de los expertos en una cuantizacion INT4 propia (grupo de 128, simetrica) y el resto en BF16. La configuracion LoRA es rango 16, alpha 32 y dropout 0, aplicada a `q/k/v/o_proj`, a las proyecciones de atencion lineal y a las proyecciones gate/up/down del experto compartido. Los expertos enrutados, el router y la tabla n-gram permanecen congelados.

Los datos se generaron integramente con Gemma 4 31B como profesor, sin reutilizar datasets publicos. La primera etapa cubre 29.994 ejemplos de japones basico (conversacion, multi-turno, keigo, redaccion, lectura, resumen, traduccion) con filtrado automatico de estructura, duplicados y caracteres simplificados. La segunda etapa anade 5.427 ejemplos de razonamiento y tool calling, con trazas de pensamiento generadas por post-racionalizacion estilo STaR. La tercera etapa (5.752 ejemplos) redibuja las trazas con la misma configuracion de inferencia usada en evaluacion, lo que corrige el problema de que el razonamiento permaneciera en ingles. El entrenamiento usa learning rate 2e-5 en la primera etapa y 1e-5 en las dos siguientes, una epoca por etapa y longitud maxima de 1024 tokens.

## Capacidades

- Generacion de texto en japones con calidad controlada: conversacion diaria, multi-turno, keigo, redaccion, lectura, resumen y traduccion.
- Traza de razonamiento (etiquetas think) en japones, con reduccion de la deriva al ingles (de 49/60 casos en ingles en la etapa 1 a 4/60 en la etapa final).
- Tool calling / function calling con validacion de 9/10 en la comprobacion puntual, incluyendo casos de envio de correo electronico.
- Razonamiento multi-paso y tareas de capacidad con y sin modo pensamiento (28/30 en ambos modos en la comprobacion final).
- Capacidades bilingues japones-ingles, aunque el foco es la salida en japones.
- Reduccion de la fuga de caracteres chinos simplificados en respuestas japonesas (de 70 caracteres a 1 en el conjunto de validacion).

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno con registro keigo y evita la mezcla de caracteres chinos simplificados, un defecto frecuente en modelos Qwen orientados a japones. Adecuado para bots de soporte en mercados japoneses.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes y traducciones con control de estilo, gracias al entrenamiento especifico en redaccion y lectura.
- Asistentes con tool calling en japones: integracion en agentes que invocan APIs (envio de correo, consulta de calendario) con definiciones de herramientas en japones, donde el modelo muestra una precision de 9/10 en la validacion interna.
- Razonamiento transparente en japones: aplicaciones que requieren mostrar la traza de pensamiento al usuario en japones (tutores, asistentes de analisis), gracias a la correccion de la deriva al ingles en la tercera etapa.
- Traduccion y localizacion japones-ingles: el modelo maneja ambos idiomas y puede usarse en pipelines de traduccion con instrucciones de sistema que fuercen el idioma de salida.
- Prototipado e investigacion sobre ajuste fino: al ser un adaptador LoRA ligero (0,1 GB) sobre un MoE de 35B, sirve como referencia para estudiar SFT multi-etapa con datos sinteticos y cuantizacion INT4 de expertos.
- Despliegue en entornos con memoria limitada: la version GGUF F16 puede ejecutarse con motores de streaming desde SSD en maquinas de 16 GB de memoria, segun el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta evaluaciones internas:

| Metrica (validacion 299 ejemplos, sin pensamiento) | Base | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|---|
| Caracteres simplificados totales | 70 | 1 | 0 | 1 |
| Respuestas con simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Respuestas tipo rechazo | 0 | 0 | 0 | 0 |
| Bucles de repeticion | 0 | 3 | 2 | 3 |
| Caracteres totales | 72.308 | 92.935 | 80.836 | 99.717 |

| Metrica (comprobacion de pensamiento, 60 casos) | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|
| Bloque de pensamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Pensamiento predominantemente en ingles | 49 | 49 | 4 |
| Acierto en tareas de capacidad (con/sin pensamiento) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Tool calling valido | 8/10 | 8/10 | 9/10 |
| Respuesta en japones con pares clave-valor | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- Adaptador LoRA: 0,1 GB en disco; requiere cargar el modelo base completo (35B) para la inferencia.
- Modelo base en BF16: aproximadamente 70 GB de VRAM, fuera del alcance de GPU de consumo.
- Version GGUF F16: aproximadamente 113 GB en disco; el autor indica que funciona en maquinas de 16 GB de memoria usando motores de streaming desde SSD.
- Cuantizaciones Q4_K_M y Q8_0: desaconsejadas por el autor porque la traza de pensamiento se invierte al ingles, aunque la exactitud de la respuesta se mantiene.
- GPU recomendadas: no especificadas por el autor; por tamano, el modelo base en BF16 requiere GPU de clase A100 80 GB o H100, y el adaptador puede combinarse con el base cuantizado en INT4 para reducir requisitos.
- Opciones de despliegue: llama.cpp (arquitectura `qwen4exp`) para la version GGUF; el adaptador safetensors es compatible con frameworks de la familia Hugging Face (vLLM, TGI, PEFT) aunque el autor no documenta configuraciones concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamachi (este modelo) | 35B totales / ~3B activos | no disponible | ja, en | Apache-2.0 | Adaptador LoRA + GGUF fusionado |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | multilingue | Apache-2.0 | Pesos completos |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible | multilingue | no disponible | Pesos completos |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Bucles de repeticion residuales: 3 de 299 casos en validacion generan repeticiones hasta el limite de tokens (por ejemplo, "towards" o "moshi" repetidos). El autor recomienda repetition penalty de 1,05 a 1,1, sin garantia de eliminacion total.
- Persiste un caracter simplificado aislado ("过") en una conversacion de la validacion.
- Deriva al ingles del razonamiento en contextos con muchas definiciones de herramientas o logs en ingles.
- Baja tolerancia a la cuantizacion: Q4_K_M y Q8_0 hacen que el pensamiento se exprese en ingles; para pensamiento en japones debe usarse F16.
- Evaluacion limitada a conjuntos internos (299 y 60 ejemplos); no hay benchmarks publicos ni evaluacion humana de fluidez.
- Hereda las caracteristicas del modelo base sin censura, incluida la ausencia de filtros de seguridad; la exactitud y seguridad de las salidas no estan garantizadas.
- Licencia Apache-2.0, que permite uso comercial, pero las restricciones del modelo base sin censura deben verificarse por separado.
- El repositorio no incluye los pesos completos: es imprescindible disponer del modelo base para su uso.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-Adapter
- Version GGUF fusionada: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
