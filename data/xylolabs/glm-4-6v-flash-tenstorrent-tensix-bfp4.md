# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen
GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo multimodal zai-org/GLM-4.6V-Flash, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura NPU con soporte tt-metal, ttnn y tt-forge). El modelo base pertenece a la familia GLM-4.5V/GLM-4.1V-Thinking de Zhipu AI (V Team), orientada a razonamiento multimodal con aprendizaje por refuerzo escalable. Esta variante no introduce cambios arquitectonicos: reempaqueta los pesos originales en formatos de coma flotante en bloque (BFP4 y BFP8) optimizados para el hardware Tensix.

El interes practico reside en que permite desplegar un modelo vision-lenguaje de aproximadamente 10.290 millones de parametros sobre NPUs Tenstorrent en lugar de GPUs convencionales, reduciendo el peso empaquetado a 9,317 GB (frente a los 20,6 GB del repositorio completo). La cuantizacion mezcla bfloat4_b en las proyecciones de atencion y en el `down_proj` del MLP, bfloat8_b en `gate_proj` y `up_proj`, y mantiene bf16 en el resto, con una divergencia media de KL de 0,023789 frente a BF16.

La ficha se centra en lo que la model card documenta: formato de pesos, procedimiento de empaquetado, permutacion de cabezas q/k y verificacion. Los datos sobre entrenamiento, contexto o benchmarks del modelo base no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) del modelo base GLM-4.6V-Flash; pesos reempaquetados para Tensix |
| Parametros totales | 10.292.777.472 (10,29 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP down; BFP8 (bfloat8_b) en MLP gate y up; bf16 en el resto |
| Idiomas soportados | zh, en (segun metadatos; la evaluacion KL incluye texto en ingles y coreano) |
| Licencia | MIT (pesos); scripts `pack_tensix.py` y `verify_grid.py` bajo Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json` e indice de shards; empaquetado posterior a ttnn |

## Arquitectura y entrenamiento
El modelo base GLM-4.6V-Flash es un transformer multimodal de la familia GLM-4.5V/GLM-4.1V-Thinking, descrita en el paper arXiv:2507.01006 como un enfoque de razonamiento multimodal versatil basado en aprendizaje por refuerzo escalable. Esta distribucion no reentrena ni modifica la arquitectura: toma los pesos publicados por zai-org y aplica una cuantizacion de coma flotante en bloque (block floating point) con GPTQ, generando tensores en formatos `bfloat4_b` y `bfloat8_b` compatibles con TT-NN.

El detalle tecnico mas relevante es la preservacion del orden de filas original de Hugging Face en las 80 matrices `self_attn.q_proj` y `self_attn.k_proj`. Para el empaquetado en TT-NN se documenta una permutacion explicita por cabeza de 128 filas: los slots 0-31 toman las filas pares 0, 2, ..., 62; los slots 32-63 toman las filas 64-95; los slots 64-95 toman las filas impares 1, 3, ..., 63; y los slots 96-127 toman las filas 96-127. Cualquier implementacion debe colocar sus pares rotatorios de forma consistente con ese layout. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar el round-trip de los valores empaquetados, con la opcion `--device` para comprobar contra el hardware.

## Capacidades
- Generacion de texto e imagen-texto a texto (pipeline `image-text-to-text`), heredada del modelo base GLM-4.6V-Flash.
- Razonamiento multimodal, segun la linea GLM-4.5V/GLM-4.1V-Thinking orientada a razonamiento con RL escalable.
- Procesamiento de entradas en chino e ingles (idiomas declarados en los metadatos).
- Ejecucion sobre aceleradores Tenstorrent Tensix mediante tt-metal, ttnn y tt-forge.
- Carga estandar con `transformers` (`AutoModelForImageTextToText`, `AutoTokenizer`) usando `dtype="bfloat16"` y `device_map="auto"`.
- Empaquetado y verificacion de matrices individuales en TT-NN con `ttnn.as_tensor` en `TILE_LAYOUT` y memoria DRAM.
- Capacidades especificas del modelo base (tool calling, modo thinking, agentes) no documentadas en esta model card: no disponibles.

## Casos de uso
- Despliegue en infraestructura Tenstorrent: el caso principal es ejecutar un modelo vision-lenguaje de 10,29 mil millones de parametros sobre NPUs Tensix, aprovechando los formatos BFP4/BFP8 para reducir el peso empaquetado a 9,317 GB y ajustarse a la memoria del acelerador.
- Servicio de descripcion de imagenes en ingles y chino: el pipeline `image-text-to-text` permite recibir una imagen y una pregunta en el chat template y devolver texto generado, adecuado para catalogacion o accesibilidad.
- Investigacion en cuantizacion de bajo bit: la carpeta `bfp4/` y el fichero `quant4.json` documentan capa por capa el formato asignado, lo que sirve para estudiar el impacto de BFP4 frente a BFP8 en atencion y MLP.
- Validacion de portabilidad de pesos: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar que el round-trip de valores empaquetados coincide con los originales antes de desplegar.
- Integracion en pipelines de transformers: la carga con `AutoModelForImageTextToText` y `device_map="auto"` facilita pruebas rapidas en entornos de desarrollo antes de pasar al empaquetado Tensix.
- Evaluacion de calidad de cuantizacion: la metrica de KL media (0,023789 sobre 16.248 posiciones de WikiText-2 y Wikipedia en coreano, con y sin chat template) sirve como referencia para decidir si la perdida es aceptable en una tarea concreta.
- Prototipado de asistentes multimodales en entornos con NPU: al mantener la licencia MIT y los formatos estandar de safetensors, se puede integrar en flujos de investigacion sin depender de GPUs.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 9,317 |
| KL media frente a BF16 | 0,023789 |
| Cobertura de la evaluacion KL | 16.248 posiciones (WikiText-2 test y Wikipedia en coreano, texto plano y con chat template) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `BENCHMARKS.md` para la comparacion completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware
- VRAM/NPU: el peso empaquetado ocupa 9,317 GB en `bfp4/`; el repositorio completo son 20,6 GB. La inferencia esta pensada para NPUs Tenstorrent Tensix, no para GPU convencional.
- GPU recomendadas: no disponibles para esta variante; el destino documentado es hardware Tensix (tt-metal/ttnn).
- Compatibilidad con GPU de consumo: no documentada. La carga con `transformers` y `dtype="bfloat16"` implicaria el modelo en bf16 (mas de 20 GB), por lo que no cabe en GPUs de consumo sin cuantizacion adicional.
- Despliegue: `transformers` para carga y generacion; tt-metal/ttnn/tt-forge para empaquetado y ejecucion en Tensix; scripts `pack_tensix.py` y `verify_grid.py` para el flujo de empaquetado y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino |
|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 (esta ficha) | 10,29 mil millones | no disponible | MIT | NPU Tenstorrent Tensix (BFP4/BFP8) |
| zai-org/GLM-4.6V-Flash (modelo base) | no disponible en la informacion | no disponible | MIT | GPU/transformers |
| GLM-4.5V / GLM-4.1V-Thinking (familia) | no disponible | no disponible | no disponible | GPU/transformers |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; la model card remite a `BENCHMARKS.md` para los rivales.

## Limitaciones y advertencias
- La cuantizacion BFP4/BFP8 introduce perdida respecto a BF16; la KL media de 0,023789 es una medida agregada y puede no reflejar el deterioro en tareas especificas.
- El modelo esta orientado a hardware Tenstorrent Tensix; no se garantiza su funcionamiento en GPU convencional con los formatos empaquetados.
- La permutacion de cabezas q/k es obligatoria para TT-NN; una implementacion que no respete el layout documentado producira resultados incorrectos.
- Idiomas declarados: chino e ingles. El coreano aparece solo en la evaluacion KL, no como idioma soportado oficialmente.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia MIT en pesos y Apache-2.0 en los scripts de empaquetado; el `NOTICE` identifica la revision de origen y los cambios, por lo que conviene revisarlo antes de uso comercial.
- No se documentan capacidades de tool calling, modo thinking ni agentes en esta variante; hay que verificar el comportamiento del modelo base antes de asumirlas en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper de la familia: arXiv:2507.01006 (GLM-4.5V and GLM-4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning)
- Benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face (contenido no incluido en la informacion disponible)
