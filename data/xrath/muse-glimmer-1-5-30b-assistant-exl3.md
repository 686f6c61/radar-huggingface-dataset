# xrath/Muse-Glimmer-1.5-30B-assistant-EXL3

## Resumen

Muse-Glimmer-1.5-30B-assistant-EXL3 es una cuantizacion EXL3 (ExLlamaV3, modo `mul1`) del drafter oficial DFlash-2 de Meta, `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo generativo autonomo, sino un modelo borrador (*draft model*) de 5 capas con atencion de ventana deslizante (SWA) disenado para decodificacion especulativa junto a cuantizaciones EXL3 del modelo objetivo Muse-Glimmer-1.5-30B.

El repositorio, publicado por el usuario xrath, ofrece dos revisiones: `main` a 6.0 bits por peso (bpw) con 2,1 GB en disco y un coste adicional de 2,06 GiB de VRAM, y la rama `4.0bpw` con 1,5 GB en disco y 1,35 GiB de VRAM adicional. La primera sacrifica casi nada de tasa de aceptacion frente al original en BF16 (5,16 GiB), mientras que la segunda esta pensada para presupuestos de 16 GB de VRAM.

Su relevancia es practica: permite acelerar la inferencia del modelo objetivo entre 1,3x y 2,5x segun carga y longitud de contexto, con un sobrecoste de memoria muy reducido. La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors bajo la libreria `exllamav3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel, 5 capas con atencion de ventana deslizante (SWA); modelo borrador para decodificacion especulativa |
| Parametros totales | 1.106.204.160 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; operado junto a objetivos con hasta 128K de contexto |
| Tipos de cuantizacion | EXL3: 6.0 bpw (rama `main`) y 4.0 bpw (rama `4.0bpw`), modo `mul1` |
| Idiomas soportados | no disponibles (el drafter opera sobre el vocabulario del modelo objetivo, ~202K tokens, con cobertura coreana, inglesa y de codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de 5 capas con atencion de ventana deslizante, pensado para generar borradores de hasta 15 tokens que el modelo objetivo verifica en un solo paso. Se apoya en capas de extraccion (*tap layers*) del modelo objetivo; por defecto ExLlamaV3 usa `[1, 13, 25, 37, 49]` con `tap_shift=0`, valor que el autor indica como empiricamente optimo.

La cuantizacion EXL3 reduce el peso del drafter de 5,16 GiB (BF16) a 2,06 GiB (6.0 bpw) o 1,35 GiB (4.0 bpw) de VRAM adicional, manteniendo una tasa de aceptacion practicamente equivalente al original en BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card solo documenta la cuantizacion del modelo base.

## Capacidades

- Generacion de borradores para decodificacion especulativa: propone hasta 15 tokens por paso que el modelo objetivo valida.
- Aceleracion de inferencia en cargas de chat corto, codigo y contexto largo (hasta 128K tokens).
- Soporte multilingue heredado del vocabulario del objetivo: coreano, ingles y codigo, con una tasa de aceptacion medida distinta por idioma.
- Integracion con TabbyAPI y con la API Python de ExLlamaV3.
- Compatibilidad con KV cache cuantizada Q8 y con el CJK Guard de 417 KB del repositorio hermano.
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling ni agentes por si mismo, y no tiene modo de razonamiento ni vision.

## Casos de uso

- Aceleracion de chat corto en GPU de 16 GB: con la rama `4.0bpw` y un objetivo EXL3 de 3,5 bpw se pasa de 15,08 a 27,95 tok/s en ingles corto (1,85x) y de 15,10 a 20,77 tok/s en coreano corto (1,38x), manteniendo el total en 13,78 GiB de VRAM.
- Generacion de codigo en produccion: con la rama `6.0bpw` sobre un objetivo EXL3 de 3,5 bpw se alcanzan 32,82 tok/s en `code_512` (2,18x) y 36,75 tok/s a 64K de contexto (2,56x), adecuado para asistentes de codigo con ventanas largas.
- Procesamiento de documentos largos (64K-128K tokens): el drafter `6.0bpw` mantiene 27,99 tok/s a 120K de contexto (1,98x frente a la linea base de 14,14 tok/s), lo que hace viable el resumen o la extraccion sobre contratos, informes o expedientes extensos.
- Despliegue en DGX Spark (GB10) con 128K de KV en Q8: el autor reporta 14,48 GiB de VRAM total con el drafter `6.0bpw`, dentro del presupuesto de la maquina, con ganancias de 1,32x a 2,56x segun carga.
- Servidores TabbyAPI multi-cliente: el drafter se integra en la configuracion YAML de TabbyAPI, que gestiona automaticamente el historial de rollback SWA y la igualdad de `max_num_tokens` entre cache objetivo y cache de borrador.
- Evaluacion comparativa de decodificacion especulativa: util para medir tasas de aceptacion por idioma (coreano, ingles, codigo) en modo greedy y con muestreo a T=1.0 frente al drafter BF16 original.
- Ajuste fino de presupuesto de VRAM en inferencia local: la diferencia de 0,71 GiB entre `6.0bpw` y `4.0bpw` permite elegir entre maxima aceptacion (24 GB+ / DGX Spark) y encaje en 16 GB.

## Benchmarks y rendimiento

Tasa de aceptacion frente al asistente en BF16 (objetivo `3.5 bpw KoMix+YAQA + CJK Guard`, `sparse_draft_head=0`):

| Drafter | VRAM extra | Greedy (KO / EN / Code) | Muestreo T=1.0 (KO / EN / Code) |
|---|---:|---|---|
| EXL3 `4.0 bpw` | +1,35 GiB | 44,8% / 55,7% / 61,2% | 33,9% / 60,2% / 45,8% |
| EXL3 `6.0 bpw` | +2,06 GiB | 44,8% / 58,1% / 62,0% | 39,8% / 57,3% / 65,4% |
| BF16 original | +5,16 GiB | 45,8% / 59,1% / 61,7% | 32,0% / 50,5% / 54,9% |

Velocidad medida en NVIDIA DGX Spark (GB10, 128K Q8 KV, T=1.0), emparejado con `xrath/Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix` y CJK Guard de 417 KB:

| Configuracion | VRAM CUDA total | `ko_short` | `en_short` | `code_512` | ctx 64K | ctx 120K |
|---|---:|---:|---:|---:|---:|---:|
| Sin drafter (base) | 12,25 GiB | 15,10 tok/s | 15,08 tok/s | 15,08 tok/s | 14,37 tok/s | 14,14 tok/s |
| + drafter `4.0bpw` | 13,78 GiB | 20,77 tok/s (1,38x) | 27,95 tok/s (1,85x) | 32,27 tok/s (2,14x) | 29,41 tok/s (2,05x) | 26,87 tok/s (1,90x) |
| + drafter `6.0bpw` | 14,48 GiB | 20,00 tok/s (1,32x) | 26,60 tok/s (1,76x) | 32,82 tok/s (2,18x) | 36,75 tok/s (2,56x) | 27,99 tok/s (1,98x) |

## Requisitos de hardware

- VRAM adicional del drafter: +2,06 GiB (`6.0bpw`) o +1,35 GiB (`4.0bpw`) sobre el objetivo. Con objetivo EXL3 de 3,5 bpw y KV Q8 a 128K, el total es de 14,48 GiB (`6.0bpw`) o 13,78 GiB (`4.0bpw`).
- GPU recomendadas: DGX Spark (GB10) para `6.0bpw` con contexto largo; GPUs de 24 GB o mas (RTX 4090, RTX 3090, A100, H100) para `6.0bpw`; GPUs de 16 GB para `4.0bpw`.
- Cabe en GPU de consumo: si, en RTX 4090 con `6.0bpw` y en GPUs de 16 GB con `4.0bpw`, siempre que el objetivo quepa en el mismo presupuesto de VRAM.
- Opciones de despliegue: TabbyAPI (recomendado, gestiona automaticamente el rollback SWA y la igualdad de `max_num_tokens`) o la API Python de ExLlamaV3. No es compatible con llama.cpp, Ollama ni vLLM, al ser un formato EXL3.
- Latencia y throughput: 20,00-32,82 tok/s con `6.0bpw` y 20,77-32,27 tok/s con `4.0bpw` en DGX Spark segun carga, frente a 14,14-15,10 tok/s sin drafter.
- Nota de ejecucion: mantener `sparse_draft_head: 0`; activarlo con 16384 reduce la velocidad de decodificacion DFlash-2 entre un 35% y un 45% al recortar tokens raros de coreano y codigo del vocabulario de 202K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de aceptacion / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-EXL3 `6.0bpw` (este) | 1,1B | 128K (con objetivo) | 44,8% / 58,1% / 62,0% greedy; 1,32x-2,56x | Apache-2.0 | Hugging Face, rama `main` |
| Muse-Glimmer-1.5-30B-assistant-EXL3 `4.0bpw` | 1,1B | 128K (con objetivo) | 44,8% / 55,7% / 61,2% greedy; 1,38x-2,14x | Apache-2.0 | Hugging Face, rama `4.0bpw` |
| DFlash-2 drafter BF16 original | 1,1B | 128K (con objetivo) | 45,8% / 59,1% / 61,7% greedy; +5,16 GiB VRAM | Apache-2.0 | `meta-models/Muse-Glimmer-1.5-30B-assistant` |

No se dispone de comparativas frente a otros drafters de decodificacion especulativa (EAGLE, Medusa, n-gram) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo objetivo Muse-Glimmer-1.5-30B cuantizado en EXL3 y no produce respuestas finales por si mismo.
- Dependencia fuerte del runtime: fuera de ExLlamaV3/TabbyAPI no es utilizable; no hay soporte para llama.cpp, Ollama ni vLLM.
- Configuracion sensible: activar `sparse_draft_head` o cambiar `tap_shift` degrada la velocidad entre un 35% y un 45% o reduce la calidad del borrador.
- Al usar la API Python directamente, es obligatorio inicializar la cache del objetivo con `max_history=16` y hacer que `draft_cache.max_num_tokens` coincida con `cache.max_num_tokens`; de lo contrario el rollback SWA falla.
- Tasa de aceptacion desigual por idioma: en coreano la aceptacion greedy ronda el 45% y con muestreo T=1.0 baja al 33-40%, muy por debajo de ingles y codigo.
- Riesgo de alucinacion: el drafter no introduce contenido nuevo, pero una tasa de aceptacion baja puede amplificar errores del objetivo en generaciones largas si el borrador se acepta de forma laxa.
- Licencia Apache-2.0 con `USAGE_POLICY.md` heredado del modelo base de Meta; conviene revisar dicha politica antes de uso comercial.
- El repositorio tiene muy pocas descargas (11) y ningun like en el momento de la consulta, sin validacion comunitaria amplia.
- No hay datos publicados sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xrath/Muse-Glimmer-1.5-30B-assistant-EXL3
- Rama 4.0 bpw: https://huggingface.co/xrath/Muse-Glimmer-1.5-30B-assistant-EXL3/tree/4.0bpw
- Modelo base (drafter oficial de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo recomendado: https://huggingface.co/xrath/Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix
