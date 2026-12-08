# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo microsoft/Phi-4-mini-reasoning, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer denso de aproximadamente 4.450 millones de parametros, especializado en tareas de razonamiento, y esta publicado bajo licencia MIT. Esta variante aplica cuantizacion en bloque de punto flotante (block floating point, BFP) sobre las capas MLP en formato bfloat4_b, mantiene la atencion en bfloat8_b y deja el resto de pesos en bf16, con el objetivo de reducir huella de memoria y ajustarse al hardware de Tenstorrent.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: permite ejecutar un modelo de razonamiento de 4,4 mil millones de parametros sobre NPUs Tensix usando las pilas tt-metal y ttnn. El repositorio incluye scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) para comprobar que los pesos cuantizados se reconstruyen correctamente en el dispositivo. El tamano empaquetado de la variante BFP4 es de 3,444 GB, frente a los 8,9 GB del repositorio completo.

El modelo esta orientado a generacion de texto en ingles y hereda las capacidades de razonamiento del Phi-4-mini-reasoning original. No incorpora vision ni audio. Su interes practico esta en escenarios de inferencia en el borde o en servidores con aceleradores Tenstorrent, donde la eficiencia energetica y la densidad de computo de las NPUs pueden ser ventajosas frente a GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de microsoft/Phi-4-mini-reasoning) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP), bfloat8_b en atencion, bf16 en el resto |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos quant4.json e index de shards) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-reasoning es un transformer denso de 4,4 mil millones de parametros entrenado por Microsoft para tareas de razonamiento. Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento con el esquema block floating point (BFP) sobre las matrices de las capas MLP (down_proj, up_proj, gate_proj) en formato bfloat4_b, mientras que las proyecciones de atencion se mantienen en bfloat8_b y el resto de pesos en bf16. La cuantizacion se realiza mediante la herramienta tensix-bfp-gptq de Xylolabs, publicada en GitHub bajo Apache-2.0.

La innovacion tecnica principal es la adaptacion del formato BFP al layout de tiles de tt-metal/ttnn, de modo que las matrices puedan cargarse directamente en DRAM del dispositivo Tensix con el dtype nativo bfloat4_b. El repositorio incluye un fichero quant4.json que describe, capa por capa, el formato aplicado, y scripts para empaquetar y verificar la reconstruccion bit a bit. La calidad de la cuantizacion se mide con divergencia KL media frente a BF16 sobre 16.192 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un valor de 1,162884 para la variante BFP4. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento multi-paso, heredado del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion de codigo y explicaciones tecnicas.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Inferencia sobre NPUs Tenstorrent Tensix mediante tt-metal y ttnn.
- Verificacion de integridad de pesos cuantizados con scripts incluidos (pack_tensix.py, verify_grid.py).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Despliegue en servidores con aceleradores Tenstorrent: el modelo esta empaquetado para cargarse directamente en DRAM de NPUs Tensix, lo que permite ejecutar un modelo de razonamiento de 4,4 B en hardware no-GPU con menor consumo energetico.
- Inferencia en el borde con NPUs de bajo perfil: la variante BFP4 ocupa 3,444 GB empaquetados, lo que facilita su integracion en dispositivos con memoria limitada y aceleracion Tensix.
- Asistentes de razonamiento tecnico en ingles: el modelo puede resolver problemas matematicos y de logica paso a paso, adecuado para herramientas internas de soporte a ingenieros.
- Generacion de codigo asistida en pipelines de desarrollo: al ser un modelo de 4,4 B, puede ejecutarse en entornos con recursos moderados para autocompletado y explicacion de fragmentos.
- Prototipado de investigacion en cuantizacion: el repositorio incluye scripts de empaquetado y verificacion que permiten estudiar el impacto del formato BFP4 en la calidad de salida.
- Benchmarking de hardware Tenstorrent: util como carga de trabajo de referencia para medir throughput y latencia de NPUs Tensix con modelos de razonamiento.
- Educacion y demos: al estar bajo licencia MIT y con un tamano manejable, sirve para demostrar inferencia cuantizada en hardware alternativo.

## Benchmarks y rendimiento

La model card proporciona unicamente una metrica de calidad de cuantizacion: divergencia KL media frente a BF16 sobre 16.192 posiciones de texto en ingles y coreano.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 (BFP4) | 1,162884 |
| Tamano empaquetado BFP4 | 3,444 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: la variante BFP4 empaquetada ocupa 3,444 GB; el repositorio completo pesa 8,9 GB. La inferencia en GPU requiere al menos 9-10 GB de VRAM en bf16 para el modelo completo, o menos si se aplica cuantizacion adicional.
- GPU recomendadas: no especificadas en la informacion; por tamano, una RTX 4090 (24 GB) o A100/H100 pueden alojar el modelo en bf16.
- NPUs objetivo: Tenstorrent Tensix con soporte tt-metal y ttnn (dtype bfloat4_b y bfloat8_b).
- Cabe en GPU consumer: si, en tarjetas con 10 GB o mas de VRAM para bf16; con cuantizacion adicional, en GPUs de 8 GB.
- Opciones de despliegue: transformers (con device_map="auto"), tt-metal/ttnn para Tensix, y scripts pack_tensix.py y verify_grid.py incluidos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP (este) | 4,45 B | no disponible | MIT | Hugging Face | Cuantizado BFP4 para Tensix |
| microsoft/Phi-4-mini-reasoning | 4,45 B | no disponible | MIT | Hugging Face | Modelo base en bf16, sin cuantizar |
| Otros modelos de razonamiento de ~4 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Solo soporta ingles; el modelo base esta orientado a ese idioma y la model card declara language: en.
- La cuantizacion BFP4 introduce perdida de calidad medible (KL media de 1,162884 frente a BF16); puede degradar tareas de razonamiento fino o generacion de codigo complejo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta variante.
- No se documentan sesgos conocidos en la informacion disponible, pero el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- La licencia MIT permite uso comercial, pero se debe citar el modelo base microsoft/Phi-4-mini-reasoning y respetar los avisos de NOTICE.
- Los scripts pack_tensix.py y verify_grid.py son de Xylolabs bajo Apache-2.0, distinta de la licencia MIT de los pesos.
- La ejecucion esta optimizada para hardware Tenstorrent Tensix; en GPU el rendimiento puede no ser representativo del diseno original.
- No se dispone de informacion sobre longitud de contexto ni sobre soporte de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks detallados: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
