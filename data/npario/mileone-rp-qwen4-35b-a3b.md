# npario/MileOne-RP-Qwen4-35B-A3B

## Resumen

MileOne-RP-Qwen4-35B-A3B es un ajuste fino de tipo LoRA (solo expertos compartidos) sobre Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parametros de los que se activan 3B. Lo desarrolla el usuario independiente npario como primera entrega publica de la serie MileMile y esta orientado a prose literaria y roleplay, con enfasis en voz de personaje, subtexto y ritmo de escena. El autor lo describe como una iniciativa comunitaria no afiliada al equipo de Qwen ni a Alibaba.

El Ajuste se realizo con 9,83M de parametros entrenables (0,03% del total de los pesos) durante un proceso de 27 minutos, con enmascaramiento de etiquetas think solo sobre prosa. El objetivo declarado es mejorar la escritura conversacional y de rol sin degradar el seguimiento de contexto largo ni las trazas de razonamiento del modelo base. Se distribuye como un unico GGUF en cuantizacion IQ4_XS (31,21 GB / 29,07 GiB) que cabe en hardware de 16 GB de VRAM junto con 32 GB de RAM mediante descarga de capas.

Es relevante porque ilustra dos tendencias actuales: ajustes finos extremadamente economicos sobre modelos MoE grandes que preservan capacidades de contexto largo y razonamiento, y la evaluacion mediante jurados ciegos con LLM en lugar de benchmarks academicos clasicos para modelos creativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con ajuste LoRA solo en expertos compartidos |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (per_layer_token_embd en iq4_nl, output.weight en q6_k) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura de mezcla de expertos de 35B parametros totales con 3B activos por token. Sobre ese base se aplica un LoRA restringido unicamente a los expertos compartidos, lo que da 9,83M de parametros entrenables, apenas el 0,03% de los pesos totales. El ajuste combina SFT y RPO (etiqueta rpo en la model card) y duró 27 minutos segun el autor. Se aplico enmascaramiento de las etiquetas think durante el entrenamiento de prosa para que el modelo mantenga las trazas de razonamiento del base sin contaminarlas con la distribucion de texto literario.

La fusion resultante se convirtio a GGUF con las herramientas oficiales de llama.cpp (convert_hf_to_gguf.py y llama-quantize) en cuantizacion IQ4_XS, manteniendo los embeddings por capa en iq4_nl y la matriz de salida en q6_k para reducir perdida de calidad. El entrenamiento busca tamano de 3B activos para inferencia rapida en escritorio: el autor lo presenta como apto para 16 GB de VRAM mas 32 GB de RAM con offload.

## Capacidades

- Generacion de texto en estilo literario y conversacional extenso.
- Roleplay y juego de personajes con continuidad de voz narradora y subtexto.
- Escritura creativa de relatos y ficcion independiente.
- Mantenimiento de contexto largo en sesiones de rol multi-turno (el autor reporta 8,05 frente a 7,01 en holdouts de long-context de SillyTavern).
- Trazas de razonamiento preservadas del modelo base (etiquetas think), con presupuesto de razonamiento configurable en llama.cpp (el autor usa --reasoning-budget 512).
- Integracion con clientes conversacionales tipo SillyTavern.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la model card.

## Casos de uso

- Roleplay interactivo en SillyTavern: el modelo esta entrenado especificamente para sesiones multi-turno con tarjetas de personaje; el resultado de RP-Bench con 0 rechazos en 20 sesiones (10 semillas adversariales y 10 NSFW) y una velocidad de 175 tok/s en RTX PRO 6000 lo hace adecuado para conversaciones en tiempo real.
- Escritura asistida de ficcion larga: el ajuste prioriza ritmo de escena y subtexto, y la cuantizacion IQ4_XS permite mantener una ventana de contexto amplia en 16 GB de VRAM para sesiones de generacion de capitulos completos.
- Bots narrativos en foros o comunidades: el formato GGUF y la compatibilidad con llama.cpp permiten desplegar un servidor local sin GPU de datacenter, servido luego por una API OpenAI-compatible.
- Generacion de guiones para novelas visuales o libros juego: el control de presupuesto de razonamiento permite equilibrar calidad de prosa frente a latencia, util en pipelines de generacion por lotes (el autor reporta 327 tok/s en RTX PRO 6000) .
- Exploracion literaria estilistica: investigadores pueden estudiar como un LoRA de 0,03% de parametros modifica estilo de prosa y voz sin tocar el resto de capacidades del base, comparando frente al Qwen4 sin ajustar.
- Prototipado local en escritorio: con 16 GB de VRAM y 32 GB de RAM el modelo puede ejecutarse via llama.cpp con offload parcial, apropiado para desarrolladores o aficionados que experimentan con personajes y narrativa sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos provienen del autor y no han sido verificados de forma independiente. Todos los modelos se evaluaron en el mismo hardware (RTX PRO 6000 de 96 GB) y con la misma configuracion de llama.cpp (temp 0,70-0,75, top_p 0,95, repeat_penalty 1,0, --reasoning-budget 512), siempre en IQ4_XS.

Tabla 1. Roundtable ciego de cuatro familias (68 juicios ciegos, calificacion 0-10 por GPT 6.2 Sol, Claude Opus 5.5, Gemini 4 Neon y MiniMax M4):

| Modelo (IQ4_XS) | RP-9 Long-Ctx y RP literario | Victorias jurado RP-9 | EQ-CW relatos (8 prompts) | Media combinada |
|---|---:|---:|---:|---:|
| MileOne-RP-Qwen4-35B-A3B | 7,61 (#1) | 16/36 | 7,15 (#2) | 7,39 |
| Qwen4-35B-A3B-Unbound | 7,41 (#2) | 13/36 | 8,63 (#1) | 7,98 |
| TheDrummer/Artemis-31B-v1.2 | 6,80 (#3) | 6/36 | 6,20 (#3) | 6,52 |
| Naphula/Goetia-26B-A4B-v1.7 | 6,59 (#4) | 1/36 | 5,93 (#4) | 6,28 |

Tabla 2. Metricas deterministas (EQ-Bench CW v3 y RP-Bench mult-turno):

| Modelo (IQ4_XS) | Slop EQ-Bench (96 relatos, menor=mejor) | Rechazos AI RP-Bench (20 sesiones) | Rep/1K NSFW (menor=mejor) | Ritmo | Velocidad RTX PRO 6000 |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-Unbound | 5,93 | 0/20 | 411,0 | 1,00 | 157,7 tok/s |
| MileOne-RP-Qwen4-35B-A3B | 10,77 | 0/20 | 387,4 (#1) | 0,94 | 175,1 tok/s |
| TheDrummer/Artemis-31B-v1.2 | 19,87 | 0/20 | 476,4 | 0,91 | 57,9 tok/s |
| Naphula/Goetia-26B-A4B-v1.7 | 29,79 | 0/20 | 466,1 | 0,68 | 205,4 tok/s |

Referencia citada por el autor: GPT-5.5 obtiene 12,92 en slop, DeepSeek V4 Flash 21,10 y Gemma 4 31B IT 29,48. El autor anota que Unbound trunco en el caso de 11,2K Iris; excluyendo ese item, RP-8 es 7,92 frente a 7,53. Las metricas del autor no han sido reproducible por terceros y las calificaciones ciegas dependen de modelos jurado propietarios.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo publicado ocupa 31,21 GB (29,07 GiB), distribuido en VRAM y RAM segun el numero de capas descargadas. El autor lo declara apto para 16 GB de VRAM mas 32 GB de RAM con offload parcial.
- GPU recomendadas: RTX PRO 6000 de 96 GB (la usada en la evaluacion, con 175 tok/s); para ejecucion sin offload conviene un minimo de 32 GB de VRAM; en el extremo consumidor, RTX 4090 de 24 GB o tarjetas de 16 GB combinadas con RAM suficiente pueden ejecutarlo con descarga de capas.
- Cabe en GPU consumer: si, en configuracion hibrida 16 GB VRAM mas 32 GB RAM, con la penalizacion de latencia que implica el offload; en tarjetas de 24 GB como RTX 4090 es viable con descarga parcial.
- Opciones de despliegue: llama.cpp (libreria declarada en la model card), servidores compatibles con endpoints de llama.cpp, integracion con SillyTavern. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: el autor reporta 175,1 tok/s en RTX PRO 6000 de 96 GB en IQ4_XS. No hay medidas de latencia por token ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento RP-9 (autor) | Disponibilidad |
|---|---|---|---|---:|---:|---|
| MileOne-RP-Qwen4-35B-A3B | MoE, LoRA shared-expert | 35B (3B activos) | no disponible | apache-2.0 | 7,61 (#1) | GGUF en HF |
| Qwen4-35B-A3B-Unbound (nokeepai) | MoE, ajuste de pesos completo | 35B (3B activos) | no disponible | no disponible | 7,41 (#2) | HF |
| Artemis-31B-v1.2 (TheDrummer) | Dense Gemma 4 | 31B | no disponible | no disponible | 6,80 (#3) | HF |
| Goetia-26B-A4B-v1.7 (Naphula) | MoE Gemma 4, merge | 26B (4B activos) | no disponible | no disponible | 6,59 (#4) | HF |

Diferencias clave: MileOne gana en roleplay de contexto largo segun los juicios del propio autor; Unbound gana en relatos independientes y slop determinista; Goetia es el mas rapido (205,4 tok/s) y el mas ligero para 16 GB; Artemis es el mas lento (57,9 tok/s) por ser denso.

## Limitaciones y advertencias

- Sesgos: no se documenta ningun analisis de sesgo en la model card; el modelo hereda los del base Qwen4-35B-A3B.
- Riesgo de alucinacion: ninguno de los benchmarks publicados mide veracidad o factualidad; el ajuste esta orientado a prosa y roleplay, no a tareas factuales.
- Contexto e idioma: no se publica la longitud de contexto soportada y el modelo solo declara ingles (en); el uso en castellano no esta validado ni documentado por el autor.
- Licencia: apache-2.0 heredada del base. Precisa verificar las condiciones del modelo base Qwen4-35B-A3B en caso de uso comercial; el autor se declara independiente y sin afiliacion a Alibaba.
- Numeros no verificados: todos los benchmarks son del autor, no reproducidos por terceros y basados en juicios ciegos de modelos propietarios (GPT 6.2 Sol, Claude Opus 5.5, Gemini 4 Neon, MiniMax M4), con alta varianza potencial en tareas subjetivas.
- Entrenamiento muy breve (27 minutos) y con un LoRA extremadamente pequeno (0,03% de los pesos): puede presentar comportamientos inestables en dominios fuera del roleplay y la ficcion.
- La cuantizacion IQ4_XS introduce perdida de precision frente a BF16; el autor solo evalua en esta cuantizacion.
- Detalle menor: la model card indica que es la primera entrega de la serie MileMile y nombra el repositorio como milemileman/MileOne-RP-Qwen4-35B-A3B, mientras que el ID efectivo en Hugging Face es npario/MileOne-RP-Qwen4-35B-A3B.
- Truncamientos observados en el modelo comparado (Unbound en el caso de 11,2K Iris) advierten de que las ventanas largas pueden fallar; no hay datos propios del modelo MileOne sobre truncamiento.

## Enlaces

- Hugging Face: https://huggingface.co/npario/MileOne-RP-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Comparativo Qwen4-35B-A3B-Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Comparativo Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Comparativo Goetia-26B-A4B-v1.7: https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7
- Harness RP-Bench: https://github.com/LeviTheWeasel/rp-benchmark
- Ecosistema llama.cpp (formato GGUF): https://github.com/ggml-org/llama.cpp
