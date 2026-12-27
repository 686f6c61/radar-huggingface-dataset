# YichengXia/qwen3.8-flash-next-jlens

## Resumen
Jacobian Lens para el modelo Qwen3.8-Flash-Next-FP8: se trata de un artefacto de interpretabilidad, no de un modelo generativo. Lo publica Yicheng Xia (usuario YichengXia de Hugging Face) y aplica el método de Jacobian Lens descrito por Gurnee et al. (2026). Su proposito es proyectar los estados residuales intermedios de cada bloque decodificador hacia el espacio de logits del modelo, de modo que puedan leerse representaciones "latentes" verbalizables antes de que el propio modelo las emita.

El repositorio cubre los 48 bloques decodificadores mas la capa de embeddings (49 mapas en total) de Qwen3.8-Flash-Next-FP8, con dimensiones `[2560, 2560]` en formato colapsado y `[2560, 10240]` cuando se preservan los 4 flujos residuales del modelo. Se ajusto sobre 1.000 prompts de WikiText-103 (`Salesforce/wikitext`, split `train`) con longitudes de 128 tokens por prompt. El tamano del repositorio es de 3,9 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia radica en que permite observar representaciones internas del modelo que la logit lens clasica no detecta hasta capas muy tardias: en el ejemplo publicado, la ruta "Italia" aparece en capas 24-32 y "euro" en la capa 40, mientras la logit lens no produce tokens legibles hasta la capa 46. Es util para analisis de circuitos, depuracion de comportamiento y estudios de representaciones en modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad (mapas jacobianos) para un transformer MoE; el modelo objetivo usa residual de 4 flujos (`hc_count=4`) |
| Parametros totales | No disponible (los mapas almacenan matrices de `2560x2560` en fp16 por capa y `2560x10240` por flujo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; el ajuste uso secuencias de 128 tokens |
| Tipos de cuantizacion | No disponible; los mapas se almacenan en fp16 (computo en bf16, acumulacion en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | `qwen-community-1.0` (declarada como `other` en la metadata) |
| Formato de pesos | `safetensors` y PyTorch `.pt` (formato Neuronpedia) |

## Arquitectura y entrenamiento
El artefacto contiene los jacobianos promedio `J_l = E[∂h_final / ∂H_l]` entre el estado residual final y el estado residual de cada bloque `l`. El objetivo `h_final` es `hyper_connection_mixer(H_47)`: la mezcla de los 4 flujos residuales tras el bloque 47 en un vector de dimension 2560, antes de la normalizacion final. Se aplica a las capas `-1` (embeddings) y `0..47` (salidas de bloque).

Hay dos ficheros de pesos. El `.pt` (642 MB) sigue el formato Neuronpedia y almacena `J[l] = Σ_b J_l[:, b, :]`, es decir, el mapa colapsado sobre los 4 flujos para el caso `h = media de los 4 flujos`. El `.safetensors` (3,2 GB) conserva el mapa completo por flujo con dimensiones `[2560, 10240]`, mas las versiones colapsadas. El ajuste uso `Salesforce/wikitext` (`wikitext-103-raw-v1`, train), parrafos de 600 o mas caracteres, 1.000 prompts, `skip_first=16` (posiciones de attention sink excluidas), sin prefijo BOS. Se ejecuto en una NVIDIA A100-SXM4-80GB de Colab con los expertos MoE en FP8 repartidos entre HBM y RAM fijada, con 40 segundos medianos por prompt y unas 11,7 horas-GPU en total. No se activo la regla de parada temprana: el cambio relativo mediano de los ultimos 100 prompts fue de 3,7e-3, con casos atipicos como el prompt 990 (`max‖J‖/√d = 895` frente a un valor tipico de 50).

## Capacidades
- Lectura de representaciones latentes intermedias: proyecta los estados residuales hacia el espacio de tokens del modelo, revelando qué esta preparado a decir varias capas antes que la logit lens.
- Inspeccion por capa: 49 mapas independientes (`-1` y `0..47`), lo que permite trazar la evolucion de una representacion a lo largo de la profundidad.
- Descomposicion por flujo residual: el fichero `.safetensors` conserva los mapas de los 4 flujos (`hc_count=4`), util para modelos con estado residual multi-flujo.
- Compatibilidad con el formato Neuronpedia, tanto por el `.pt` como por la convencion de colapso usada tambien en DeepSeek-V4-Flash.
- Registro de convergencia por prompt en CSV (`mean_rel_change`, `max_norm`, tiempos), que permite auditar la calidad del ajuste.
- No genera texto ni atiende peticiones; es una herramienta de analisis para el modelo Qwen3.8-Flash-Next-FP8.

## Casos de uso
- Analisis de circuitos y representaciones: extraer `J[l]` para una prompt y seguir como una entidad intermedia (por ejemplo, "Italia") aparece antes que la respuesta final ("euro") en la capa 40, lo que permite comparar rutas de razonamiento multi-paso entre prompts.
- Depuracion de respuestas erroneas: dado un fallo del modelo, proyectar los estados residuales de las capas medias y tardias para localizar en que capa se consolida la respuesta incorrecta, facilitando decidir si el fallo es de facto o de recuperacion.
- Investigacion academica sobre verbalizacion: replicar la metodologia de Gurnee et al. (2026) sobre un modelo MoE contemporaneo y comparar la legibilidad latente entre la jacobian lens y la logit lens.
- Estudio de la dinamica de flujos residuales: con el `.safetensors`, analizar como se reparte una representacion entre los 4 flujos antes de la mezcla final del bloque 47.
- Validacion de hipotesis sobre attention sinks: el ajuste excluye `skip_first=16`, por lo que el artefacto sirve para comprobar que las representaciones fuera de esas posiciones no estan dominadas por artefactos de attention sink.
- Integracion en pipelines de interpretabilidad: cargar el `.pt` en el servidor de inferencia de Neuronpedia o en scripts propios (`lm_head(final_norm(h @ J[l].T))`) para auditar un conjunto de prompts en produccion.
- Trazabilidad de alineacion: registrar qué tokens emergen en capas 24-32 para detectar sesgos o problemas de politicas antes de la generacion final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica explicitamente que aun no ha evaluado cuantitativamente el artefacto con la evaluacion de lectura latente del paper (por ejemplo, pass@10 o Recall@10 frente a la logit lens). Los unicos datos numericos disponibles son las metricas del ajuste: 1.000 prompts, 40 s medianos por prompt, 11,7 horas-GPU totales, `mean_rel_change` mediano de 3,7e-3 sobre los ultimos 100 prompts y un caso atipico de `max‖J‖/√d = 895` en el prompt 990.

## Requisitos de hardware
- Inferencia del artefacto: cabe en una GPU consumer. El `.pt` ocupaba 642 MB en disco y se carga en memoria como diccionario de 49 matrices `2560x2560` en fp16, con un total teorico en torno a 640 MB; el `.safetensors` (3,2 GB) se carga como 4 flujos de `2560x10240` en fp16.
- GPU recomendadas: cualquier GPU con 8-12 GB de VRAM es suficiente para la lectura; para el ajuste original se uso una NVIDIA A100-SXM4-80GB en Colab, condicionado por el modelo objetivo en FP8 (expertos MoE repartidos entre HBM y RAM fijada).
- Despliegue: carga directa con PyTorch (`torch.load(..., weights_only=True)`) o `hf_hub_download`; el `.pt` tambien es compatible con el servidor de inferencia de Neuronpedia. No aplican servidores habituales de inferencia de texto (vLLM, TGI, llama.cpp, Ollama) porque el artefacto no genera texto.
- Latencia y throughput: no se han publicado medidos para la lectura en inferencia; el unico dato de rendimiento es el ajuste (40 s medianos por prompt, 11,7 horas-GPU totales en A100).

## Comparativa con modelos similares

| Artefacto | Modelo objetivo | Capas | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jacobian Lens Qwen3.8-Flash-Next (este) | Qwen/Qwen3.8-Flash-Next-FP8 | `-1` y `0..47` (49 mapas) | `.pt` (642 MB) y `.safetensors` (3,2 GB) | `qwen-community-1.0` | Hugging Face, 0 descargas |
| Jacobian Lens DeepSeek-V4-Flash (convencion Neuronpedia citada) | DeepSeek-V4-Flash | No disponible | Formato Neuronpedia | No disponible | Referida en Neuronpedia; detalles no disponibles |
| Logit lens clasica | Cualquiera | Todas | Scripts de analisis | No aplica | Comunidad abierta; resultados menos anticipatorios que J-lens |
| Referencia `anthropics/jacobian-lens` | Distintos (reutilizable) | Configurable | Codigo Python | No disponible | GitHub (codigo de referencia) |

## Limitaciones y advertencias
- Sin evaluacion cuantitativa publicada (pass@10, Recall@10 u otras del paper) frente a la logit lens; el autor lo declara como pendiente.
- El ajuste no cumplio la regla de parada temprana (10 prompts consecutivos con cambio relativo < 0,002); la metrica final mediana de 3,7e-3 se refiere al maximo sobre las 49 capas, por lo que no es directamente comparable con otros lenses de Neuronpedia.
- Casos atipicos con jacobianos muy grandes (prompt 990, `max‖J‖/√d = 895` frente a ~50); con 1.000 prompts su efecto sobre la media es pequeno pero no nulo.
- La convencion del `.pt` (`J[l] = Σ_b J_l[:, b, :]`) asume `h = media de los 4 flujos`; usarlo con otra combinacion de flujos introduce sesgo. Para analisis por flujo hay que usar el `.safetensors`.
- El ajuste uso 1.000 prompts de WikiText-103 en ingles y secuencias de 128 tokens, sin prefijo BOS: la generalizacion a otros idiomas, dominios o longitudes mas largas no esta verificada.
- Licencia `qwen-community-1.0`, declarada como `other`: es necesario revisar los terminos del fichero LICENSE enlazado antes de uso comercial o de redistribucion de derivados.
- El repositorio no registra descargas ni likes, y no consta un proceso de revision externa del artefacto.
- El ejemplo publicado no es una validacion formal; es una ilustracion de una unica prompt.

## Enlaces
- Hugging Face del artefacto: https://huggingface.co/YichengXia/qwen3.8-flash-next-jlens
- Ficheros en el repositorio: https://huggingface.co/yicheng768617/qwen3.8-flash-next-jlens/tree/main/qwen3.8-flash-next/jlens/Salesforce-wikitext
- Modelo objetivo (Qwen3.8-Flash-Next-FP8): https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/LICENSE
- Paper de referencia (Gurnee et al., 2026): https://transformer-circuits.pub/2026/workspace/index.html
- Codigo de referencia: https://github.com/anthropics/jacobian-lens
- Codigo de ajuste del autor: https://github.com/xiayicheng3-code/Qwen3.8FlashNextJ-lens (commit `443b4b0`)
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
- Perfil del autor: https://huggingface.co/YichengXia
