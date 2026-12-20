# sammyliu/Optimist-W4A16-LTX25

## Resumen

Optimist-W4A16-LTX25 es una derivada cuantizada en pesos (weight-only, PTQ) de CMU-AIRe/Optimist, un modelo de accion mundial (world-action model) para robotica construido sobre el trunk de video LTX-2.5 de 14B y un Action Expert de profundidad completa. Lo publica el usuario sammyliu y su proposito principal es reducir el consumo de VRAM de aproximadamente 62–65 GiB del modelo original hasta 17,4 GiB, permitiendo ejecutar el pipeline completo (trunk de video, Action Expert y decodificador VAE) en una unica GPU de consumo de 24–32 GB.

La cuantizacion aplica INT4 simetrico por grupos de 128 a las capas lineales grandes del trunk de video (536 capas) e INT8 simetrico por canal a los expertos de accion, propiocepcion y PDD (488 capas), manteniendo en BF16 el VAE, las normalizaciones, los embeddings y las cabezas pequenas. El checkpoint ocupa 11,39 GB en disco (3 shards safetensors, 3.862 tensores) y comprime los pesos lineales de 33,50 GB a 9,62 GB (factor 3,48x). El modelo esta orientado a manipulacion bimanual con el sistema YAM y se distribuye bajo la licencia comunitaria LTX-2.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model: trunk de video LTX-2.5 (14B) + Action Expert de profundidad completa + decodificador VAE; implementado en JAX/Flax (NNX) |
| Parametros totales | 14B en el trunk de video LTX-2.5 (parametros totales del conjunto no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico group-128 (packed uint8) en el trunk; INT8 simetrico per-channel en los expertos; BF16 sin cuantizar en VAE, norms, embeddings y cabezas pequenas |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | ltx-2.x-community-license (con LTX Acceptable Use Policy, Gemma Terms y Apache 2.0 en componentes) |
| Formato de pesos | safetensors (3 shards, 3.862 tensores, 11,39 GB) |

## Arquitectura y entrenamiento

El modelo combina un trunk de video difusor LTX-2.5 de 14B con un Action Expert de profundidad completa y un decodificador VAE, formando un world-action model para manipulacion bimanual. La cuantizacion es weight-only post-training (PTQ): los pesos se descomprimen capa por capa en tiempo de ejecucion mediante `jax.lax.optimization_barrier`, de modo que las activaciones permanecen en 16 bits (W4A16 en el trunk, W8 en los expertos). El encoder de texto Gemma 4 se obtiene de Lightricks/LTX-2.5-Diffusers y se ejecuta en streaming capa por capa en CPU, ocupando 0 GB de VRAM y menos de 2,5 GB de RAM, con cache por prompt (0 ms en repeticiones).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la estrategia de cuantizacion diferenciada: INT4 para el trunk de video (mayor volumen de parametros) e INT8 para los expertos de accion, preservando la fidelidad de los chunks de accion. El checkpoint requiere aplicar un parche de loader (`optimist_low_vram.patch`) sobre el repositorio MaxSobolMark/Optimist para funcionar.

## Capacidades

- Generacion de chunks de accion para manipulacion robotica bimanual (sistema YAM), con chunks de 90 pasos y video de 3 segundos.
- Razonamiento viso-motor integrado: el trunk de video procesa observaciones visuales y el Action Expert produce acciones.
- Soporte de tareas de imagen-a-robot (`yam_i2rt` en el preflight oficial).
- Ejecucion en una sola GPU de consumo gracias a la cuantizacion weight-only.
- Encoder de texto Gemma 4 en streaming por CPU con cache de prompts.
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingues, al tratarse de un modelo de robotica.

## Casos de uso

- Manipulacion bimanual en robot YAM: el modelo genera chunks de accion de 90 pasos a partir de observaciones visuales, adecuado para tareas de pick-and-place y ensamblaje con dos brazos.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 17,4 GiB de VRAM, permite ejecutar el pipeline completo en una RTX 5090 de 32 GB sin servidores de datacenter.
- Investigacion en world-action models: la cuantizacion W4A16 facilita experimentar con el modelo Optimist en laboratorios con recursos limitados.
- Prototipado rapido de politicas robotica: la latencia calida de 1,0 s por chunk de 3 segundos permite iterar en entornos simulados o reales.
- Validacion de fidelidad de cuantizacion: el preflight oficial de 16 comprobaciones (16/16 PASS, ancla de 0,0 cm, paso maximo de 5,1 mm) sirve como referencia para evaluar derivadas cuantizadas.
- Integracion en pipelines de control robotico: el servidor de politica (`serve_5090_quantized.sh`) expone el modelo en un puerto para consumo desde un controlador externo.

## Benchmarks y rendimiento

| Metrica | CMU-AIRe/Optimist original | Optimist-W4A16-LTX25 (RTX 5090) |
|---|---:|---:|
| VRAM GPU (politica + decodificador VAE) | ~62–65 GiB (89,2 GiB con Inkling) | 17,4 GiB (17.418 MiB / 32.607 MiB) |
| RAM host (con Gemma 4 en streaming CPU) | no disponible | 18 GiB |
| Inferencia calida (video 3 s + chunk 90 pasos) | no disponible | 1,0 s (140,2 s en frio, primer JIT + prompt) |
| Preflight oficial Optimist (`yam_i2rt`) | no disponible | 16/16 PASS (ancla 0,0 cm, paso maximo 5,1 mm) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,4 GiB verificados en RTX 5090 de 32 GB (politica + decodificador VAE); disenado para GPUs de 24–32 GB.
- GPU recomendadas: NVIDIA RTX 5090 32 GB (verificada); cualquier GPU de 24–32 GB compatible con JAX/Flax.
- Cabe en GPU de consumo: si, en GPUs de 24–32 GB como la RTX 5090.
- RAM host: 18 GiB con Gemma 4 en streaming por CPU (menos de 2,5 GB de RAM para el encoder de texto).
- Opciones de despliegue: servidor de politica incluido (`scripts/serve_5090_quantized.sh`) sobre el repositorio MaxSobolMark/Optimist con el parche `optimist_low_vram.patch`; requiere JAX/Flax.
- Latencia y throughput: 1,0 s de inferencia calida por chunk de 3 segundos; 140,2 s en frio (primer JIT + prompt); 0 ms en prompts repetidos gracias a la cache del encoder de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optimist-W4A16-LTX25 | 14B (trunk) | no disponible | 17,4 GiB VRAM, 1,0 s/chunk, preflight 16/16 | ltx-2.x-community-license | Hugging Face (sammyliu) |
| CMU-AIRe/Optimist | 14B (trunk) | no disponible | ~62–65 GiB VRAM (original sin cuantizar) | no disponible | Hugging Face (CMU-AIRe) |
| Lightricks/LTX-2.5-Diffusers | no disponible | no disponible | no disponible | LTX-2.x | Hugging Face (Lightricks) |

No se dispone de otros world-action models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4/INT8 introduce perdida de precision frente al modelo original; aunque el preflight pasa 16/16, no se documenta una comparativa exhaustiva de degradacion en tareas reales.
- Requiere aceptar los terminos de LTX-2.5 en Hugging Face y aplicar parches manuales al repositorio de inferencia; no es un despliegue directo.
- La licencia ltx-2.x-community-license incluye la LTX Acceptable Use Policy y terminos de Gemma; es necesario revisar las restricciones de uso comercial antes de produccion.
- Dependencia de JAX/Flax y de assets externos (VAE y Gemma 4 de Lightricks/LTX-2.5-Diffusers), lo que complica la reproducibilidad.
- El primer arranque tarda 140,2 s por la compilacion JIT y el prompt; no es apto para escenarios que requieran arranque instantaneo.
- No se documentan sesgos, riesgos de alucinacion ni cobertura multilingue, al ser un modelo de robotica y no de lenguaje.
- El modelo esta especializado en manipulacion bimanual con YAM; su generalizacion a otras plataformas roboticas no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/sammyliu/Optimist-W4A16-LTX25
- Modelo base: https://huggingface.co/CMU-AIRe/Optimist
- Modelo base (LTX-2.5): https://huggingface.co/Lightricks/LTX-2.5-Diffusers
- Repositorio de inferencia: https://github.com/MaxSobolMark/Optimist
- Licencia: https://huggingface.co/sammyliu/Optimist-W4A16-LTX25/blob/main/LICENSE-LTX-2.x.txt
