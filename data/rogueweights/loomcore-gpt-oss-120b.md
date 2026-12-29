# RogueWeights/LoomCore-gpt-oss-120b

## Resumen

LoomCore-gpt-oss-120b es un checkpoint de investigacion derivado de `openai/gpt-oss-120b`, extraido y empaquetado por RogueWeights en formato MLX. No es un modelo afinado ni una cuantizacion clasica para inferencia generativa: es lo que el autor denomina el "Core OS" del modelo donante, un subconjunto de 835 tensores que ocupa 2,39 GB de pesos (2,42 GB de repo) frente a los 63,4 GB del checkpoint MXFP4-Q8 original, es decir, 26,5 veces menos.

El interes principal es de interpretabilidad mecanicista y de investigacion sobre estructura interna de MoE: el checkpoint permite hacer "docking" de cartuchos de expertos entre familias de modelos y medir respuestas de enrutamiento con una politica de renormalizacion (`renorm_if_hit`). El autor reporta puntuaciones de 91,7 % en arabe y 58,3 % en Linux en pruebas montadas, frente al 0,0 % de seis controles aleatorios disjuntos, aunque el backend de chat interactivo (`loom serve`) todavia no esta conectado para el formato Harmony de gpt-oss.

Es relevante ahora porque propone una via para diseccionar y recombinar MoEs de 120B con una huella de 2,4 GB y un pico de 5,30 GB de VRAM transmitiendo una capa cada vez, algo inviable con el checkpoint completo en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de `openai/gpt-oss-120b`, 36 capas, sin `shared_expert`, `d=2880`) |
| Parametros totales | No disponible (el repo contiene 835 tensores extraidos, 2,39 GB de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos MXFP4 de origen; extraccion empaquetada en 4-bit (tag `4-bit`) |
| Idiomas soportados | No disponibles (el autor reporta pruebas en arabe, Linux y suajili) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria `mlx`), repo de 2,4 GB |

## Arquitectura y entrenamiento

El checkpoint es una extraccion del modelo donante `openai/gpt-oss-120b`, un transformer MoE de 36 capas con dimension de modelo `d=2880` y sin expertos compartidos (`shared_expert`), a diferencia de otros MoE como Qwen o DeepSeek. Los expertos tienen granularidad ancha: `d=2880` e `intermediate=2880`, lo que implica unos 13,2 MB por experto en MXFP4 y cartuchos `k=512` de aproximadamente 6,8 GB cada uno.

No se describe un proceso de entrenamiento nuevo: el autor indica que se trata de una extraccion de investigacion verificada en un harness independiente. La innovacion tecnica es el montaje de cartuchos de expertos con politicas de enrutamiento (`renorm_if_hit` o `shrinkage_renorm` acotada) y la carga en streaming capa a capa, con un pico de 5,30 GB de RAM de GPU y un tiempo de carga de 0,47 s. La generacion sin expertos montados no es fluida, lo que confirma que el artefacto es un sustrato de inspeccion, no un modelo listo para uso generativo.

## Capacidades

- Inspeccion de estructura interna y analisis de enrutamiento de expertos en un MoE de 120B.
- Docking entre familias: el autor reporta `cos = 0.8786` (`R² = 0.5803`) al acoplar `OLMo-2-1B` en la capa `L04` sobre 12.660 pares de tokens con tokenizadores distintos (98,3 % de cobertura).
- Puntuaciones de montaje verificadas (`renorm_if_hit`): 91,7 % en arabe (95,8 % con pila de 6 vias), 58,3 % en Linux y 45,8 % en suajili, frente a 0,0 % en 6 de 6 controles aleatorios disjuntos.
- Streaming de capas para inferencia o analisis con memoria acotada.
- No soporta por ahora chat interactivo: `loom serve` no esta conectado al formato Harmony de gpt-oss.
- Generacion de texto coherente solo con expertos montados; sin montaje, la salida no es fluida.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar el Core OS de 2,39 GB y analizar que tensores concentran la funcionalidad del MoE original sin necesidad de desplegar los 63,4 GB del checkpoint.
- Estudios de enrutamiento de expertos: instrumentar el enrutador con distintas politicas (`renorm_if_hit`, `shrinkage_renorm`) y medir el efecto sobre tareas concretas.
- Experimentos de transferencia entre familias: acoplar cartuchos de expertos de modelos pequenos como `OLMo-2-1B` en capas concretas y validar la alineacion con pares de tokens de tokenizadores distintos.
- Analisis multilingue comparado: reproducir las pruebas en arabe, suajili y codigo Linux para estudiar como se distribuye la capacidad linguistica entre expertos.
- Docencia y formacion: usar el harness de extraccion como ejemplo practico de anatomia de un MoE 120B con requisitos de memoria moderados (pico de 5,30 GB).
- Auditoria de artefactos derivados: verificar la correspondencia tensor a tensor (835 tensores) entre un derivado y el donante antes de publicar checkpoints propios.
- Prototipado de politicas de montaje disperso: probar combinaciones de cartuchos `k=512` (unos 6,8 GB cada uno) en un entorno MLX antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son de verificacion del montaje:

| Metrica | Valor |
|---|---|
| Huella de pesos | 2,39 GB (835 tensores) |
| Tamano del repo | 2,4 GB |
| Tiempo de carga | 0,47 s |
| Pico de RAM de GPU (streaming por capas) | 5,30 GB |
| Reduccion frente a MXFP4-Q8 (63,4 GB) | 26,5x |
| Docking `OLMo-2-1B` → `L04` | `cos = 0.8786`, `R² = 0.5803` |
| Puntuacion montada, arabe | 91,7 % (95,8 % pila de 6 vias) |
| Puntuacion montada, Linux | 58,3 % |
| Puntuacion montada, suajili | 45,8 % |
| Controles aleatorios disjuntos | 0,0 % (6 de 6) |

## Requisitos de hardware

- RAM de GPU: pico de 5,30 GB con streaming de una capa a la vez; el conjunto completo de pesos ocupa 2,39 GB.
- Cabe en GPUs de consumo con 8 GB o mas de memoria unificada o VRAM; el backend es MLX, por lo que el entorno objetivo es Apple Silicon.
- Se ha verificado en un harness de extraccion independiente, no en un servidor de chat interactivo.
- Opciones de despliegue: herramientas `rogueweights/scry` y `rogueweights/loom`; descarga con `hf download RogueWeights/LoomCore-gpt-oss-120b`. No se reporta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de carga (0,47 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| LoomCore-gpt-oss-120b | 835 tensores extraidos (2,39 GB) | No disponible | MLX (4-bit, MXFP4 de origen) | Apache-2.0 | Experimental, sin chat interactivo |
| `openai/gpt-oss-120b` (MXFP4-Q8) | No disponible en la informacion | No disponible | No disponible | Apache-2.0 | Modelo completo, 63,4 GB |
| `mlx-community/gpt-oss-120b-MXFP4-Q8` | No disponible | No disponible | MLX | Apache-2.0 | Donante inmediato de la extraccion |

No se dispone de datos para comparar frente a otros MoE de tamano similar (Qwen o DeepSeek) mas alla de la diferencia citada: those MoEs tienen `shared_expert` y granularidad mas fina, con cartuchos `k=512` por debajo de 1 GB.

## Limitaciones y advertencias

- No es un modelo generativo listo para produccion: sin expertos montados la generacion no es fluida, y el backend de chat `loom serve` no esta conectado al formato Harmony de gpt-oss.
- `gpt-oss-120b` no tiene `shared_expert`, por lo que los montajes dispersos exigen la politica `renorm_if_hit` o `shrinkage_renorm` acotada.
- Granularidad de experto ancha (`d=2880`, `intermediate=2880`): cada experto pesa unos 13,2 MB en MXFP4 y un cartucho `k=512` ronda los 6,8 GB, mucho mayor que en MoE de grano fino.
- Es un derivado independiente de RogueWeights, no afiliado ni avalado por OpenAI.
- El repositorio tiene 0 descargas y 0 likes y se creo el 29 de diciembre de 2026: no hay validacion comunitaria independiente.
- No se publican idiomas soportados, longitud de contexto, parametros activos ni benchmarks estandar, lo que impide evaluar capacidades generales.
- Las metricas positivas reportadas provienen de pruebas de montaje del propio autor, no de evaluaciones independientes.
- Licencia Apache-2.0 del derivado; debe verificarse el cumplimiento de los terminos del modelo donante en usos comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/LoomCore-gpt-oss-120b
- Herramienta scry: https://github.com/rogueweights/scry
- Herramienta loom: https://github.com/rogueweights/loom
- Web del autor: https://rogueweights.com/
- Paper: *The Hidden Operating System Inside Large Language Models* — https://doi.org/10.5281/zenodo.25676413
- Modelo donante: `openai/gpt-oss-120b` (Apache-2.0), via `mlx-community/gpt-oss-120b-MXFP4-Q8`
