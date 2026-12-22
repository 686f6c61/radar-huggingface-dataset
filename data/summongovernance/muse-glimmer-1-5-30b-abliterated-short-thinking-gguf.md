# SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF es una cuantizacion GGUF (UD-Q4_K_XL) del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario SummonGovernance. Sobre los pesos base se han aplicado dos modificaciones escritas directamente en los pesos: una ablacion de la direccion de rechazo (abliteration, segun el metodo de OpenUncensored) y una edicion de la cabeza de salida que reduce aproximadamente un 64 % la longitud del razonamiento con esfuerzo `xhigh`, sin necesidad de ajustar samplers, logit bias ni prompts.

El modelo esta pensado para inferencia local con llama.cpp y orientado a generacion de texto conversacional con soporte de tool calling y sesiones de agente. El fichero principal pesa 20,5 GB y contiene solo el modelo de texto, sin proyector de vision ni drafter. El repositorio completo ocupa 41,0 GB.

Su relevancia radica en que combina una cuantizacion de 4 bits con matrices criticas preservadas en Q8_0 (las 104 matrices afectadas por la abliteration y la cabeza de salida), lo que evita perder la direccion de ablacion por redondeo, y en que corrige un fallo de la primera version que truncaba tool calls largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (configuracion reportada en RTX 5090 con 4 slots) |
| Tipos de cuantizacion | UD-Q4_K_XL (Q4_K en 313 matrices, Q8_0 en 104 matrices y cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimension del modelo). Se conoce que la cabeza de salida tiene dimensiones 202.048 x 6.656 sin termino de bias, y que la abliteration se aplica sobre la proyeccion de salida de atencion y la proyeccion down del MLP de las capas 0 a 51, lo que indica al menos 52 capas.

El proceso de edicion parte de los pesos base de `meta-models/Muse-Glimmer-1.5-30B`, cuantizados por Unsloth como `UD-Q4_K_XL`. La abliteration aplica la edicion de rango 1 `W' = (I - s v v^T) W` con `s = 1.0` sobre las matrices indicadas; cada matriz se desquantiza de Q4_K, se edita y se almacena en Q8_0. La direccion de rechazo residual tras el redondeo es del 0,6 % de su tamano original (peor matriz 0,7 %), frente al 56-76 % que se conservaria almacenando en 4 bits.

La edicion de razonamiento corto modifica dos conjuntos de filas de `output.weight`. El logit de un token se calcula como `20 * tanh(m * (w . h) / 20)` con `m = 0.1961`. Se anade un vector `v` a la fila del token `<|eom|>` (token 200007), ajustado por ridge sobre 136.124 posiciones registradas de sesiones de agente reales, con objetivos de -20 dentro de tool calls, -6 dentro de respuestas y una rampa log-lineal de -6 a +24 entre 150 y 800 tokens de razonamiento. Ademas, 17 filas de tokens de hedge (Perhaps, Maybe, possibly, Alternatively, But, Wait, Actually, Hmm y variantes) llevan un desplazamiento constante de -17. Los vectores se ajustaron sobre la release NVFP4 del modelo; la cabeza de salida de este fichero coincide con la de esa release con un coseno de 0,989.

## Capacidades

- Generacion de texto conversacional en formato de mensajes con direccionamiento `to=self` (razonamiento) y `to=user` (respuesta), cerrados con `<|eom|>`; el modelo no usa etiquetas think.
- Razonamiento con esfuerzo configurable (`--reasoning-effort xhigh`), con la edicion de razonamiento corto activa por defecto.
- Tool calling y function calling, con correccion especifica para evitar el corte prematuro de llamadas largas (690 a 3.135 tokens).
- Sesiones de agente multi-turno con hasta 4 slots y contexto de 49.152 tokens en la configuracion reportada.
- Generacion de codigo y matematicas: no hay datos especificos en la informacion disponible.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles; el fichero es solo de texto, sin proyector de vision.
- Modo sin censura (abliterated): se ha eliminado la direccion de rechazo en las capas 0 a 51.

## Casos de uso

- Agentes locales con tool calling: el modelo puede gestionar sesiones de agente con llamadas a herramientas largas sin truncamiento, gracias a la correccion de la fila `<|eom|>` que reduce a 0 % la probabilidad de corte en llamadas de 690 a 3.135 tokens.
- Asistentes de codigo en local: con 49.152 tokens de contexto y soporte de function calling, puede integrarse en flujos de edicion de codigo y ejecucion de herramientas en un servidor llama.cpp con `--jinja`.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo en una unica GPU de consumo (23,2 GB de VRAM con 4 slots en RTX 5090).
- Razonamiento con coste controlado: la edicion de razonamiento corto reduce la longitud de razonamiento de 2.219 a 298 tokens en mensajes de mas de 1.500 tokens, adecuada para pipelines donde la latencia importa.
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration y de las ediciones de la cabeza de salida sobre el comportamiento de rechazo y la verbosidad del razonamiento.
- Despliegue en entornos con requisitos de privacidad: inferencia 100 % local con llama.cpp, sin dependencia de APIs externas, con licencia Apache-2.0.
- Evaluacion de cuantizaciones: comparar el efecto de preservar matrices criticas en Q8_0 frente a cuantizaciones puras de 4 bits.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Incluye mediciones propias sobre sesiones de agente registradas (temperatura 1,0, top-k 64, top-p 0,95):

| Metrica | Sin editar | Primera version | Esta version |
|---|---|---|---|
| Probabilidad de corte de tool call (690-3.135 tokens, media de 13) | 0 % | 19,9 % | 0 % |
| Razonamiento, mensajes < 50 tokens (27) | 16 | 16 | 16 |
| Razonamiento, 50-150 tokens (26) | 87 | 83 | 82 |
| Razonamiento, 150-500 tokens (31) | 207 | 191 | 180 |
| Razonamiento, 500-1.500 tokens (24) | 720 | 379 | 319 |
| Razonamiento, > 1.500 tokens (13) | 2.219 | 384 | 298 |

La tabla se calculo con las filas de salida del propio fichero sobre estados ocultos grabados de la release NVFP4, no es una ejecucion en vivo. La primera version se ejecuto en vivo en llama.cpp b13559 (12 prompts, 4 slots, esfuerzo xhigh): 12.344 tokens de razonamiento pasaron a 3.777, con 6 de 7 respuestas verificables correctas en ambos casos. En una RTX 5090 (32 GB): 23,2 GB de VRAM con 4 slots y contexto de 49.152 tokens, 69 tok/s por peticion individual.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23,2 GB con 4 slots y contexto de 49.152 tokens en una RTX 5090 (32 GB); el fichero GGUF pesa 20,5 GB.
- GPU recomendadas: RTX 5090 (32 GB) verificada; por tamano, encajan GPUs de 24 GB o mas (RTX 4090, RTX 3090) con contexto reducido, y GPUs de datacenter (A100, H100) para mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 5090 con la configuracion reportada; en GPUs de 24 GB requiere reducir contexto o slots.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning-effort xhigh -ngl 99`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: 69 tok/s por peticion individual en RTX 5090 con 4 slots y contexto de 49.152 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF) | 27,9 B | 49.152 tokens (config. reportada) | UD-Q4_K_XL + Q8_0 en matrices criticas | Apache-2.0 | Abliterated, razonamiento corto, 20,5 GB |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 27,9 B | no disponible | UD-Q4_K_XL | Apache-2.0 | Cuantizacion base sin ediciones; 4,8 GB mas pequeno |
| meta-models/Muse-Glimmer-1.5-30B | 27,9 B | no disponible | Pesos originales | Apache-2.0 | Modelo base sin cuantizar ni editar |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 27,9 B | no disponible | no disponible | no disponible | Origen de la edicion de abliteration |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo en las capas 0 a 51: el modelo puede generar contenido que los modelos alineados rechazarian. El repositorio incluye `USAGE_POLICY.md` de Meta que debe revisarse antes de uso en produccion.
- La edicion de razonamiento corto fuerza el cierre del razonamiento con `<|eom|>`: en tareas que requieran cadenas de razonamiento muy largas puede degradar la calidad de la respuesta (en la prueba en vivo, 6 de 7 respuestas verificables fueron correctas, pero la muestra es pequena).
- La primera version del fichero truncaba tool calls largos en un 19,9 % de los casos; hay que verificar que el sha256 empieza por `74ed309e` y no por `7373aa90`.
- Los vectores de edicion se ajustaron sobre la release NVFP4 y la cabeza de salida coincide con coseno 0,989, no de forma exacta.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible.
- Sesgos conocidos e idiomas soportados: no disponibles.
- El fichero no incluye proyector de vision ni drafter: no soporta entrada de imagenes ni decodificacion especulativa con ese drafter.
- La licencia Apache-2.0 cubre el repositorio, pero `LICENSE` y `USAGE_POLICY.md` son ficheros de Meta y pueden imponer condiciones adicionales de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF
- Variante Basalt con la misma edicion de razonamiento corto: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt
- Cuantizacion base de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Origen de la abliteration: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
