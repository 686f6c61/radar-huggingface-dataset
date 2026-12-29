# SlayerLab/Wrobel-Cwir-1.7B-v0.6-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.6-GGUF es una cuantizacion en formato GGUF del checkpoint de investigacion SlayerLab/Wrobel-Cwir-1.7B-v0.6, desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota). El modelo parte de LiquidAI/LFM3-1.7B Instruct en su variante no-thinking y se ha afinado mediante RLVR (aprendizaje por refuerzo con recompensa verificable) para mejorar el seguimiento de instrucciones en polaco.

Se trata de un checkpoint experimental de investigacion (work-in-progress, 1 seed de entrenamiento) con 1.728.801.600 parametros. Los autores reportan que la mejora se concentra en IFEVAL-PL (55,41 a 60,74), manteniendo tool calling, conocimiento y codigo al nivel del modelo base, pero sin alcanzar la ganancia prevista en IFBench y Multi-IF.

Es relevante porque demuestra un caso de adaptacion RLVR para idioma polaco sobre un modelo pequeno, y porque publica el archivo Q8_0 exacto que se evaluo en el benchmark agent-arena del propio autor, algo poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma detallada; base LiquidAI/LFM3-1.7B linaje LFM3 |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 32.768 tokens (configurado en la guia de llama-server) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

Arquitectura familiar LFM3 de LiquidAI, el autor no detalla la estructura interna en la model card. El modelo parte de LiquidAI/LFM3-1.7B Instruct (non-thinking) y se afina con RLVR (Reinforcement Learning with Verifiable Rewards) para mejorar instruction following en polaco. Los prompts de entrenamiento provienen de datasets publicos bajo Apache-2.0 y CC-BY-4.0.

El checkpoint se entreno con un unico seed. Los autores ejecutaron una regla de publicacion pre-registrada, cuyo veredicto fue INCONCLUSIVE, motivo por el cual el modelo se etiqueta como WIP. Las conversiones a GGUF se realizaron con llama.cpp release b13561 (convert_hf_to_gguf.py a f16, despues llama-quantize). El archivo Q8_0 publicado es identico byte a byte al archivo evaluado en el espacio agent-arena.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Seguimiento de instrucciones (instruction following), especialmente en polaco.
- Tool calling y function calling, evaluados con BFCL V4.
- Razonamiento y conocimiento general (evaluado con GPQA Diamond).
- Generacion de codigo (evaluado con LiveCodeBench v6).
- Modo thinking desactivado obligatoriamente; el modelo no entrenado ni evaluado con thinking activo.
- Conversaciones multi-turno con plantilla de chat embebida de LiquidAI.

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno con 32k de contexto y un seguimiento de instrucciones reforzado especificamente en polaco.
- Asistentes de codigo en produccion: proporciona tool calling y generacion de codigo al nivel del modelo base, integrable en pipelines que requieran agentes ligeros.
- Pipelines de agentes con tool calling: gracias a BFCL V4 y al soporte de function calling, encaja como agente de bajo coste en despliegues edge.
- Asistentes de idioma y traduccion: soporte nativo de pl/en con buen instruction following en polaco para tareas de rewriting o resumen.
- Despliegue local con llama.cpp u Ollama: el archivo unico Q8_0 de 1,8 GB permite servir el modelo en equipos consumer con poca VRAM.
- Evaluacion y reproduccion de investigacion: al ser el archivo exacto evaluado en agent-arena, sirve para reproducir resultados de RLVR en polaco.
- Chat conversacional embebido en LM Studio: la ficha proporciona instrucciones explicitas para servir el modelo localmente.

## Benchmarks y rendimiento

Evaluados sobre Q8_0, non-thinking, con el mismo instrumento y muestreo por benchmark que la baseline:

| Benchmark | LFM3-1.7B Instruct (no-think) | v0.6 |
|---|---:|---:|
| IFEVAL-PL 675 | 55.41 | 60.74 |
| IFBench (x3) | 34.78 | 34.22 |
| Multi-IF | 65.96 | 66.81 |
| BFCL V4 Overall | 42.44 | 42.16 |
| BFCL V4 Multi-Turn | 41.38 | 41.25 |
| GPQA Diamond | 45.58 | 45.71 |
| LiveCodeBench v6 | 26.29 | 28.00 |

## Requisitos de hardware

- VRAM estimada: ~2 GB para el archivo Q8_0 en precision de carga (~1,8 GB de pesos y overhead del runtime).
- GPU recomendadas: cualquier GPU consumer reciente con al menos 4 GB de VRAM (RTX 3060, 4060, etc.) o GPU de datacenter (A100, H100) si se despliega en lote.
- Cabe en GPU consumer: si, con margen amplio en instrucciones como RTX 3060 o superiores.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), LM Studio, Ollama u otros runtimes compatibles con GGUF. La ficha recomienda servir con `enable_thinking` desactivado.
- Latencia y throughput: no disponible de forma medida en la informacion proporcionada. El muestreo recomendado es temperature 0.6, top-p 0.95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.6-GGUF | 1,7B | 32k | RLVR instruction following pl | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B Instruct | 1,7B | No disponible en la informacion | Modelo base generalista | LFM Open License v1.0 | Hugging Face |
| SlayerLab/Wrobel-Cwir-1.7B-v0.6 | 1,7B | No disponible | Version bf16 del mismo modelo | LFM Open License v1.0 | Hugging Face |

El modelo es una cuantizacion del checkpoint v0.6, por lo que sus resultados son directamente comparables con el base LiquidAI/LFM3-1.7B Instruct y con la version bf16. No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion (WIP), con un unico seed de entrenamiento y regla de liberacion pre-registrada INCONCLUSIVE: no es apto como sustituto de produccion sin evaluacion adicional.
- No entrenado ni evaluado con thinking activado: hay que forzar `enable_thinking=false` en la plantilla; el template embebido lo activa por defecto.
- Solo polaco e ingles; sin soporte multilingue declarado mas alla de estos dos idiomas.
- Riesgo de alucinacion inherente a modelos de 1,7B; GPQA Diamond 45,71 y LiveCodeBench 26,29 son resultados modestos.
- Licencia LFM Open License v1.0: el uso comercial solo se permite a usuarios o entidades legales con ingresos anuales no superiores a 10 millones de USD.
- Los prompts de entrenamiento provienen de datasets Apache-2.0 y CC-BY-4.0; las atribuciones estan en el modelo principal.
- No es aconsejable como fuente de asesoramiento profesional segun los propios autores.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.6-GGUF
- Modelo base (bf16): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.6
- Espacio de evaluacion: https://huggingface.co/spaces/SlayerLab/agent-arena
- Modelo base original: LiquidAI/LFM3-1.7B (referenciado en la model card)
