# scratchery/gpt-oss-120b-3bit

## Resumen

`scratchery/gpt-oss-120b-3bit` es una cuantizacion en 3 bits (con receta mixta de anchos) del modelo `openai/gpt-oss-120b`, convertida al formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 120.000 millones de parametros totales, y esta version reduce el peso en disco y en memoria a unos 48 GiB mediante cuantizacion afin de precision mixta: 3 bits para los expertos MLP (que concentran el 98 % de los parametros), 4 bits para atencion y embeddings, 8 bits para el router y bf16 para normas, sesgos y sumideros de atencion.

La relevancia de esta ficha radica en que documenta una receta de cuantizacion no uniforme disenada especificamente para un MoE de 128 expertos, donde las cuantizaciones uniformes de bajo bit degradan gravemente la coherencia. El autor publica ablaciones controladas que justifican por que la atencion y el router no pueden bajar de 4 y 8 bits respectivamente, y por que 3 bits es el suelo para los expertos en el tamano de 120b. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 128 expertos, top-4 routing |
| Parametros totales | 120.000 millones (modelo base `openai/gpt-oss-120b`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (expertos MLP, grupo 64), 4-bit affine (atencion q/k/v/o, embeddings, lm_head, grupo 64), 8-bit affine (router, grupo 64), bf16 sin cuantizar (normas, sumideros de atencion, sesgos lineales) |
| Idiomas soportados | ingles (segun la model card y los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (10 shards), `config.json` con mapa de cuantizacion por modulo |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos y enrutamiento top-4. Esta version no reentrena el modelo: es una conversion de pesos del release oficial `openai/gpt-oss-120b` (que usa expertos MXFP4 en grupo 32 y bf16 en el resto) realizada con `mlx_lm` y `mlx.core.quantize` por tensor para las pilas de expertos, ya que `QuantizedSwitchLinear` no dispone de `to_quantized` y `nn.quantize` no las alcanza. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica principal es la receta de cuantizacion de ancho mixto, respaldada por ablaciones controladas del autor: (1) la atencion es la parte fragil, y a 2 bits colapsa la salida en repeticiones incluso con el resto a 4 bits; (2) a 120b, 3 bits es el suelo para los expertos, ya que una variante de 2 bits produce incoherencia con 128 expertos, mientras que la misma receta es coherente en 20b con 32 expertos; (3) el router se mantiene a 8 bits porque el enrutamiento top-4 sobre 128 expertos es muy sensible (la diferencia mediana entre el 4.o y el 5.o logit en 120b es de 0,039). El autor senala que estas conclusiones coinciden con los modos `mixed_*` de `mlx_lm`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat harmony incluida (`chat_template.jinja`), con canales de analisis y final que se renderizan correctamente mediante `apply_chat_template`.
- Razonamiento en el canal de analisis: el autor valida razonamiento coherente en prompts cortos y largos con sondas greedy.
- Razonamiento tipo "harmony" fuera de la caja segun la model card.
- Capacidades de codigo, matematicas, tool calling y agentes: no documentadas en la informacion disponible para esta cuantizacion concreta.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo ocupa unos 48 GiB de memoria unificada, por lo que puede ejecutarse en Mac Studio o MacBook Pro de gama alta con 64 GB o mas, usando `mlx_lm` sin GPU dedicada.
- Prototipado de agentes conversacionales en ingles: la plantilla harmony y los canales de analisis/final permiten construir asistentes multi-turno con trazas de razonamiento separadas del texto final.
- Evaluacion de tecnicas de cuantizacion: la receta mixta y las ablaciones publicadas sirven como referencia para disenar esquemas de cuantizacion en otros MoE con muchos expertos.
- Investigacion sobre enrutamiento MoE: mantener el router a 8 bits permite estudiar el comportamiento de top-4 sobre 128 expertos sin el sesgo que introduce una cuantizacion agresiva del router.
- Desarrollo y depuracion de pipelines MLX: el `config.json` con mapa de cuantizacion por modulo facilita inspeccionar y modificar la receta por capas.
- Generacion de texto en entornos con memoria limitada: frente al release oficial en MXFP4, esta version reduce el peso en disco a 102,9 GB de repo (unos 48 GiB en memoria) para hardware con menos RAM unificada.
- Fine-tuning o adaptacion ligera en MLX: al estar en formato MLX y safetensors, es compatible con el ecosistema `mlx_lm` para LoRA y ajustes posteriores (no documentado por el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta validaciones cualitativas con sondas greedy y ablaciones de coherencia (2-bit vs 3-bit en expertos, 2-bit vs 4-bit en atencion).

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 48 GiB en disco y en memoria segun la model card; el repo ocupa 102,9 GB por incluir 10 shards safetensors y posiblemente artefactos adicionales.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro de gama alta). No es ejecutable en GPU NVIDIA con MLX.
- Cabe en GPU consumer: no en GPUs consumer NVIDIA; en Apple Silicon solo en configuraciones de 64 GB o mas.
- Opciones de despliegue: `mlx_lm` (libreria declarada), con `load` y `generate`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `scratchery/gpt-oss-120b-3bit` | 120b (MoE, 128 expertos) | no disponible | 3-bit mixto MLX (~48 GiB) | Apache-2.0 | Hugging Face, MLX |
| `openai/gpt-oss-120b` | 120b (MoE, 128 expertos) | no disponible | MXFP4 expertos + bf16 | Apache-2.0 | Hugging Face, release oficial |
| Variante 20b de la misma receta (mencionada en la model card) | 20b (MoE, 32 expertos) | no disponible | 2-bit/3-bit mixto | Apache-2.0 (heredada) | no disponible como enlace concreto |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- La cuantizacion a 3 bits en expertos introduce degradacion respecto al modelo base; el autor documenta que 2 bits en expertos produce incoherencia en 120b, por lo que 3 bits es el limite inferior practico.
- El router a 8 bits es critico: reducir su precision altera la seleccion de expertos por el estrecho margen entre el 4.o y el 5.o logit (mediana 0,039).
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de factualidad en la informacion disponible.
- Requiere ~48 GiB de memoria unificada, lo que excluye la mayoria de equipos consumer y todas las GPU NVIDIA con MLX.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y no se documentan restricciones adicionales del autor de la cuantizacion.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Repositorio con 131 descargas y 0 likes: poca validacion comunitaria; el autor solo reporta sondas greedy cualitativas.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento extendido en esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/scratchery/gpt-oss-120b-3bit
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Libreria MLX: https://github.com/ml-explore/mlx
- `mlx_lm`: https://github.com/ml-explore/mlx-lm
