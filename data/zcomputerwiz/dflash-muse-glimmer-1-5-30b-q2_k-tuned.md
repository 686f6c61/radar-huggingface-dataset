# zcomputerwiz/dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned

## Resumen

`dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned` es un modelo borrador (draft model) en formato GGUF publicado por el usuario `zcomputerwiz`, disenado para decodificacion especulativa con el modelo objetivo Muse Glimmer 1.5 30B. No es un modelo generativo autonomo: su funcion es proponer tokens rapidamente para que el modelo objetivo los verifique, acelerando la inferencia sin alterar la calidad final del texto.

La propuesta tecnica se centra en minimizar el coste por borrador (~8 ms frente a ~11,5 ms de una variante `Q4_K`) manteniendo la tasa de aceptacion. Para ello combina cuantizaciones mixtas: matrices feed-forward en `Q2_K` ajustadas directamente en 2 bits, proyecciones de atencion y entrada en `Q4_K`, convolucion local en `Q8_0` y una cabeza de salida recortada a 81.920 tokens.

Es relevante ahora porque ilustra una tendencia practica en inferencia local: especializar modelos borrador de bajo coste para flujos de agentes de codigo, con un repositorio de solo 3,2 GB y despliegue sobre GPUs de consumo (el autor lo entreno y evaluo en una AMD RX 6800).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (dflash2) sobre base Muse-Glimmer-1.5-30B; capas feed-forward `Q2_K`, atencion y proyeccion de entrada `Q4_K`, convolucion local `Q8_0` |
| Parametros totales | No disponible (el recuento de parametros de la ficha de Hugging Face no esta verificado; el modelo base se denomina 30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: `Q2_K` (feed-forward, GPTQ y ajuste directo en 2 bits), `Q4_K` (atencion y proyeccion de entrada), `Q8_0` (convolucion local) |
| Idiomas soportados | Ingles (`en` en metadatos); el subconjunto de vocabulario cubre el 99,9 % de texto de agentes y codigo y el 99,6 % de ingles general |
| Licencia | MIT |
| Formato de pesos | GGUF (`dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned2.gguf`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa compatible con la ruta `draft-dflash2` de `llama.cpp`. Su estructura replica la del objetivo solo en las partes necesarias para proponer tokens: matrices feed-forward cuantizadas a 2 bits mediante GPTQ sobre transcripciones de agentes en ingles y texto general, y posteriormente ajustadas directamente en formato de 2 bits sin redondeo posterior (se desplazo el 2,9 % de los niveles de 2 bits). Las proyecciones de atencion y de entrada se mantienen en 4 bits por su mayor sensibilidad, y la convolucion local se cuantiza desde `BF16` a `Q8_0` sin perdida medible. La cabeza de salida se recorta a 81.920 de los 202.048 tokens del objetivo, copiada del archivo del modelo objetivo.

El ajuste fino se realizo durante 3 pasadas sobre 609.000 tokens generados por el modelo objetivo, compuestos por transcripciones de agentes en ingles (estilo Claude Code, SWE-agent y mini-SWE-agent) y conversaciones generales en ingles. El entrenamiento se llevo a cabo el 25 de diciembre de 2026 en una AMD RX 6800. Los scripts de cuantizacion, recorte de vocabulario/cabeza, ajuste de politica y evaluacion estan incluidos en el repositorio, aunque las rutas requieren edicion y los datos de entrenamiento grabados fueron eliminados.

## Capacidades

- Proposicion de tokens para decodificacion especulativa en `llama.cpp` (rama `vulkan-muse-dflash2`, commit `77e3c8727` o posterior).
- Aceleracion de flujos de agentes de codigo: el autor reporta ~172 t/s con prompts de agente en una RX 6800.
- Generacion de borradores para texto general en ingles (~78 t/s reportados) y tras prompts de 9.000 tokens (~88 t/s).
- Soporte de muestreo probabilistico configurable (`--spec-draft-sampling probabilistic`, `p-min`, `n-max`, `n-verify`, `p-reach`, `p-long`).
- Compatibilidad con endpoints por los tags declarados (`endpoints_compatible`).
- No es un modelo conversacional autonomo: no genera respuestas finales por si mismo, solo candidatos que el modelo objetivo verifica.
- Cobertura de vocabulario limitada a 81.920 tokens; no ofrece borradores utiles en idiomas distintos del ingles.

## Casos de uso

- Aceleracion de servidores de agentes de codigo: desplegar el borrador junto a Muse Glimmer 1.5 30B en `llama.cpp` con `--spec-type draft-dflash2` para elevar el throughput en prompts de tipo Claude Code, SWE-agent o mini-SWE-agent, donde el autor mide ~172 t/s en RX 6800.
- Inferencia local en GPU de consumo: con 3,2 GB de repositorio y cuantizacion mixta `Q2_K`/`Q4_K`, permite acompanar al modelo objetivo en tarjetas de gama media como la RX 6800 sin agotar la VRAM.
- Reduccion de latencia en tareas de autocompletado de codigo: al proponer hasta 15 tokens por borrador con verificacion de 7 (`--spec-draft-n-max 15`, `--spec-draft-n-verify 7`), disminuye el tiempo por token en entornos interactivos.
- Servicio de chat en ingles con ventanas largas: el autor reporta ~88 t/s tras un prompt de 9.000 tokens, util para asistentes con historial extenso en ingles.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye scripts de benchmarking (`dfs.cpp`, `score.sh`, `pa.py`, `pb.py`) para medir tasa de aceptacion y velocidad frente a otras cuantizaciones.
- Investigacion sobre cuantizacion de modelos borrador: la mezcla `Q2_K`/`Q4_K`/`Q8_0` con ajuste directo en 2 bits sirve como referencia reproducible para estudiar el equilibrio entre coste por borrador y aceptacion.
- Integracion en pipelines de agentes con tool calling: el modelo objetivo verifica cada token, por lo que el borrador puede incorporarse sin cambiar la semantica de las llamadas a herramientas del objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de throughput y aceptacion:

| Metrica | Valor reportado |
|---|---|
| Coste por borrador | ~8 ms (frente a ~11,5 ms con `Q4_K`) |
| Throughput con prompts de agente | ~172 t/s (en `p-long 0.5`, RX 6800) |
| Throughput con prompts generales | ~78 t/s |
| Throughput tras prompt de 9.000 tokens | ~88 t/s |
| Ganancia esperada vs. v1 (`Q2_K-tuned`) en 4 repos reales de agente | +3,6 % (± 1,0 %) de velocidad; +0,6 % para `Q4_K` |
| Ganancia vs. v1 en configuracion de agente no vista | +0,6 % a +0,8 % (± 0,2 %) |
| Ganancia vs. v1 en textos generales en ingles | -0,4 % a +0,3 % |
| Ganancia en textos de agente retenidos (held-out) | +2,3 % a +3,5 %, muy sesgada hacia patrones de Claude Code, SWE-agent y mini-SWE-agent |

## Requisitos de hardware

- VRAM estimada para el borrador: el repositorio ocupa 3,2 GB, por lo que el modelo completo en `Q2_K`/`Q4_K`/`Q8_0` cabe en torno a 3-4 GB de VRAM. No hay cifra oficial desglosada por capas.
- GPU del autor y referencia de rendimiento: AMD RX 6800, con las cifras de throughput anteriores.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU con 4 GB o mas de VRAM libre deberia poder cargar el borrador, siempre que el backend `vulkan-muse-dflash2` de `llama.cpp` soporte el dispositivo.
- Cabe en GPU de consumo: si, segun el tamano del archivo (3,2 GB); el autor lo ejecuto en una RX 6800.
- Opciones de despliegue: `llama.cpp` rama `vulkan-muse-dflash2`, commit `77e3c8727` o posterior, con `--spec-type draft-dflash2`. No se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Configuracion recomendada: `-bs -fa on`, muestreo probabilistico, `temperature 1.0`, `top-p 0.95`, `top-k 20`, `min-p 0`.
- Latencia y throughput: ~8 ms por borrador; ~172 t/s en prompts de agente, ~78 t/s en prompts generales y ~88 t/s tras un prompt de 9.000 tokens (RX 6800).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned (v2) | Borrador dflash2 para Muse Glimmer 1.5 30B | 3,2 GB | Mixta `Q2_K`/`Q4_K`/`Q8_0` | No disponible | MIT | +3,6 % de velocidad vs. v1 en repos de agente |
| dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned (v1) | Borrador dflash2, version anterior | No disponible | `Q2_K` | No disponible | MIT | Referencia base de la comparacion del autor |
| Variante `Q4_K` del mismo borrador | Borrador dflash2 | No disponible | `Q4_K` | No disponible | MIT | ~11,5 ms por borrador; +0,6 % de velocidad vs. v1 |
| Otros borradores para decodificacion especulativa | Draft models genericos | No disponible | Diversas | No disponible | Diversas | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Restriccion de vocabulario: el borrador solo puede proponer su subconjunto de 81.920 tokens. En idiomas distintos del ingles los borradores seran mas cortos y la velocidad menor, aunque la exactitud de la salida final no se ve afectada porque el modelo objetivo verifica cada token.
- Sesgo de dominio: las ganancias de velocidad sobre el borrador `Q2_K` original se concentran en flujos de agentes parecidos al conjunto de entrenamiento (Claude Code, SWE-agent, mini-SWE-agent); en texto general las diferencias caen dentro del ruido de medida (~3 %).
- Dependencia de una rama concreta de `llama.cpp` (`vulkan-muse-dflash2`, commit `77e3c8727` o posterior); no funciona con versiones estandar del runtime.
- Requiere el modelo objetivo Muse Glimmer 1.5 30B (en `GSQ-RCO IQ3_XXS`) para producir texto final; por si solo no genera respuestas utilizables.
- No es un modelo instruct ni conversacional: los tags incluyen `conversational`, pero su funcion declarada es la de borrador.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- Los datos de entrenamiento grabados fueron eliminados y los scripts requieren edicion de rutas, lo que limita la reproducibilidad exacta del ajuste.
- Licencia MIT: permite uso comercial, pero conviene revisar tambien las condiciones del modelo objetivo y de la rama de `llama.cpp` utilizada.
- Riesgo de alucinacion: no aplica directamente al borrador, ya que el objetivo verifica los tokens; cualquier error de contenido recae en el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/zcomputerwiz/dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned
- Modelo base (referenciado en la ficha): Muse-Glimmer-1.5-30B
- Rama de `llama.cpp` requerida: `vulkan-muse-dflash2`, commit `77e3c8727` (sin URL directa en la informacion disponible)
- Scripts incluidos en el repositorio: `scripts/` (`gptq.py`, `mix.py`, `sweep.py`, `head.py`, `vcov.py`, `vsel.py`, `vnet*.py`, `ord-3.npy`, `pol4.py`, `dfs.cpp`, `score.sh`, `pa.py`, `pb.py`) y `scripts/train/`
