# Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF

## Resumen

Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo Epigon-Delphinus-Gamma v3.3, un ajuste fino de Gemma-4 12B orientado a rol (roleplay), escritura creativa y direccion de partidas de rol de mesa (Game Master / TTRPG). El autor es Provider, que distribuye toda una constelacion de variantes (Alpha, Beta, Gamma, Delta, Epsilon) sobre distintas bases.

El modelo resuelve un problema muy concreto: los asistentes conversacionales genericos rechazan contenidos propios de una partida de rol o de ficcion adulta y tienden a producir texto repetitivo y formulas manidas ("slop"). Esta variante combina un ajuste SFT quirurgico con DPO especificamente disenado para reducir rechazos y cliches, y anade soporte nativo de tool calling pensado para integrarse en Open Game Master y SillyTavern.

La relevancia practica esta en que ofrece pesos en formato GGUF de 5,67 a 11,80 GiB, lo que permite ejecutar un modelo de 11.907.350.576 parametros en GPU de consumo de 8 GB con contexto extendido, con cuantizaciones calibradas por imatrix y una receta de despliegue documentada para llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma-4); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion recomendada de llama-server; no se especifica el contexto nativo maximo del modelo base |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (calibracion imatrix en Q6_K, Q4_K_M, IQ4_XS y Q3_K_M) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de 42,6 GB; pesos completos en BF16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16` y se entrena en dos etapas documentadas para la version v3.3. La etapa 1 es un SFT con LoRA quirurgico: rango 16, alfa 32, 95 pasos, con supervision exacta del token de parada `<|tool_response>` de Gemma-4 y enmascarado de payload (50 y 51 ejemplos respectivamente). Las torres de vision y audio del modelo base se dejan intactas, lo que conserva la capacidad multimodal.

La etapa 2 es DPO de reduccion de slop: primero la version v3.1 con 106 pares durante 2 epocas (margen +6,544) y despues un pulido unificado v3.3 con 188 pares auditados contra fugas de datos, 1 epoca, beta=0,11, nll_w=0,22 y lr=1,0e-5, hasta un margen final de +6,724. El autor reporta que con ello el slop en una prueba de 9 tarjetas baja a 1 impacto (solo "copper", 8/9 limpio), ningun nombre de slop en 2.717 palabras de partida Cyberpunk y 5/5 de tool calling nativo sin envoltorios.

Las cuantizaciones de bits bajos se calibran con `llama-imatrix` (48 chunks de texto de calibracion no perteneciente a Epigon, perplejidad final 10,5740 ± 0,25839).

## Capacidades

- Generacion de texto y escritura creativa de formato largo, con enfasis en narracion y consistencia de personaje.
- Rol (roleplay) y direccion de partidas de mesa (TTRPG, D&D) con personajes persistentes a lo largo de aventuras multi-turno.
- Tool calling / function calling nativo: acciones de combate, tiradas de habilidad y generacion de imagenes, con control del token de parada para no filtrar respuestas falsas de herramienta dentro de la prosa.
- Integracion documentada con Open Game Master y SillyTavern.
- Capacidad multimodal (vision) heredada del modelo base; segun el autor, no se toca durante el ajuste.
- Modo de razonamiento por canal (`<|channel>thought`), desactivable con `--reasoning off` en llama-server.
- Ajuste DPO orientado a reducir rechazos y cliches repetitivos.

## Casos de uso

- Direccion de partidas de rol de mesa en Open Game Master: el modelo actua como Game Master emitiendo tool calls estructurados para combate y tiradas de habilidad, con el contexto de 65K tokens necesario para sostener una campana larga sin perder continuidad.
- Partidas conversacionales en SillyTavern: la variante esta entrenada para mantener el personaje y evitar respuestas moralizantes, y su cuantizacion IQ4_XS cabe en 8 GB de VRAM con 16K-24K de contexto usando KV q8_0.
- Escritura de ficcion y narrativa interactiva: la reduccion de slop entrenada con DPO limpia frases formulaicas, lo que la hace adecuada para borradores de novela o guion generados por capitulos.
- Generacion de imagenes durante la partida: el tool calling nativo permite que el modelo pida imagenes de escena mientras escribe la narracion, sin inyectar texto de respuesta de herramienta en la prosa.
- Despliegue en equipos de consumo con GPU de 8 GB: la tabla del autor recomienda Q3_K_M (5,67 GiB) para contexto de 32K o mas en Windows de 8 GB, y IQ4_XS (6,18 GiB) como mejor relacion calidad/tamano en 8 GB.
- Servidor local multiusuario con llama-server: la configuracion `-np 2 --kv-unified --cache-ram 0` evita que llamadas pequenas del lector desalojen la cache del prompt de la historia, util para entornos de 16 GB de memoria unificada.
- Experimentacion de investigacion sobre alineacion permisiva: el modelo forma parte de una constelacion con datasets CC-BY-ND-4.0 publicados, util para estudiar el impacto de DPO en tasas de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas del proceso de ajuste: margen DPO final de +6,724, perplejidad de calibracion imatrix de 10,5740 ± 0,25839, 1 impacto de slop en una prueba de 9 tarjetas con 8/9 limpio, 0 nombres de slop en 2.717 palabras de partida Cyberpunk y 5/5 de tool calling nativo sin envoltorios.

## Requisitos de hardware

- VRAM estimada por cuantizacion (segun el autor): Q8_0 11,80 GiB; Q6_K 9,11 GiB; Q4_K_M 6,87 GiB; IQ4_XS 6,18 GiB; Q3_K_M 5,67 GiB.
- GPU recomendadas: segun las notas del autor, 16-24 GB o mas para Q8_0; 12-16 GB para Q6_K; 10-12 GB para Q4_K_M; 8 GB para IQ4_XS y Q3_K_M con KV cache q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con IQ4_XS (16K-24K de contexto) o Q3_K_M (32K+ de contexto). Para 16 GB de memoria unificada hay una receta especifica con `--cache-ram 0` y `-np 2 --kv-unified`.
- Opciones de despliegue: llama-server (llama.cpp) con la orden documentada, incluyendo `-ngl 99`, `--flash-attn on`, `--jinja`, `--reasoning off`, `--cache-type-k q8_0 --cache-type-v q8_0`, `--temp 0,72 --top-p 0,9 --min-p 0,05`. Otros motores (vLLM, Ollama, TGI) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF | 11.907.350.576 | GGUF (5 cuantizaciones) | apache-2.0 | Variante Gamma de la constelacion; rol, escritura creativa y tool calling |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster (BF16) | 11.907.350.576 | safetensors (BF16) | apache-2.0 | Mismo modelo sin cuantizar; punto de partida de estas GGUF |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA | no disponible | adaptadores LoRA | apache-2.0 | Ajuste reutilizable sobre la base |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster | no disponible | BF16, GGUF, NVFP4+DFlash2+Vision | no disponible en la informacion proporcionada | Misma familia y tarea, base de 30B |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster | no disponible | BF16, GGUF | no disponible en la informacion proporcionada | Misma familia sobre Gemma-4 E4B, menor tamano |

## Limitaciones y advertencias

- Es un ajuste fino "uncensored" con DPO permisivo: cabe esperar una tasa reducida de rechazos, lo que traslada al operador la responsabilidad de filtrar contenidos en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados de exactitud factual, matematica ni codigo.
- No se especifican los idiomas soportados; aunque la base Gemma-4 suele ser multilingue, la model card no confirma idiomas.
- El modo de razonamiento viene activado por defecto en el chat template; si no se pasa `--reasoning off`, el modelo gasta tokens dentro del canal de pensamiento antes de responder, lo que degrada latencia y coste en rol.
- El tool calling depende de la implementacion del motor: el autor documenta `--jinja` y el token de parada `<|tool_response>` de Gemma-4; otros motores pueden no respetar el enmascarado de payload.
- La licencia declarada es apache-2.0, pero los datasets asociados son CC-BY-ND-4.0, lo que restringe la creacion de derivados a partir de esos datos.
- En 8 GB de VRAM solo entran las cuantizaciones IQ4_XS y Q3_K_M con KV cache q8_0; usar Q4_K_M o superiores obliga a descarga de capas a CPU.
- El repositorio pesa 42,6 GB por contener todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- La model card cita contenido adulto y tematicas de rol; no es adecuado para entornos infantiles o corporativos sin moderacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Modelo base BF16: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Adaptadores LoRA: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
