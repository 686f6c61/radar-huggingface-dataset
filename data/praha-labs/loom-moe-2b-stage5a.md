# Praha-Labs/Loom-MOE-2B-Stage5a

## Resumen

Loom-MOE-2B-Stage5a es un modelo de lenguaje de tipo Mezcla de Expertos (MoE) publicado por Praha-Labs. Se trata de un modelo derivado de Qwen3.5-2B mediante un proceso de "upcycling" a arquitectura MoE, entrenado con un ajuste supervisado (SFT) identificado como Stage-5a, que segun la model card corresponde al checkpoint final de esa etapa. El repositorio es un respaldo privado del proyecto Loom-MOE, exportado al formato de plugin de vLLM para Hugging Face.

El modelo cuenta con 2.732.483.008 parametros totales (unos 2,73 mil millones) y un tamano de repositorio de 10,9 GB en formato safetensors. El tag de arquitectura es `qwen3_5_text`, lo que indica que reutiliza el tokenizador y posiblemente parte de la estructura de texto de la familia Qwen3.5. La licencia figura como "other", sin especificar terminos concretos en la informacion disponible.

La relevancia de este modelo es limitada para el publico general: se trata de un checkpoint intermedio de un proyecto de investigacion privado, con cero descargas y cero likes en el momento de la consulta, y una model card extremadamente escueta que no documenta datos de entrenamiento, idiomas, rendimiento ni condiciones de uso. Resulta util principalmente como referencia tecnica para quienes siguen experimentos de upcycling MoE sobre modelos densos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de Expertos (MoE) derivada de Qwen3.5-2B (tag `qwen3_5_text`) |
| Parametros totales | 2.732.483.008 (2,73 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | safetensors (formato de plugin vLLM) |

## Arquitectura y entrenamiento

La arquitectura es una Mezcla de Expertos construida mediante upcycling de un modelo denso Qwen3.5-2B. El proceso de upcycling consiste en convertir las capas feed-forward densas de un transformer en capas MoE con multiples expertos, de modo que el modelo conserva el conocimiento del modelo base mientras incrementa su capacidad total de parametros sin disparar el coste computacional por token (solo se activan un subconjunto de expertos). El checkpoint se exporto desde un estado de entrenamiento (`ckpt/s5a_A_dl2.pt`) que incluye el `state_dict` de `train.py`, un parametro `route_scale` (propio de los routers MoE) y los argumentos de entrenamiento.

El entrenamiento corresponde a un ajuste supervisado (SFT) de la etapa 5a, identificado como final. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). La designacion "arm A dl2" sugiere que forma parte de una comparativa de configuraciones experimentales, pero los detalles no estan documentados en la informacion proporcionada.

## Capacidades

- Generacion de texto: capacidad esperada por herencia de Qwen3.5-2B, aunque no verificada en la informacion disponible.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado; los idiomas no figuran en la model card.
- Capacidades especiales (modo thinking, vision, audio): no documentado.
- Compatibilidad con vLLM: si, el export esta pensado para el plugin de vLLM (`serve/export_hf.py`).

## Casos de uso

- Investigacion sobre upcycling MoE: el modelo sirve como referencia para estudiar como se comporta un Qwen3.5-2B convertido a MoE con un SFT especifico, comparando su salida con el modelo denso original.
- Experimentacion con el plugin de vLLM para Loom: al estar exportado en el formato de plugin de vLLM, permite probar la integracion de arquitecturas MoE personalizadas en dicho servidor de inferencia.
- Evaluacion de checkpoints intermedios: util para analizar el efecto de la etapa Stage-5a frente a etapas anteriores del mismo proyecto, si se dispone de ellas.
- Prototipado de bajo coste en GPU de consumo: con 2,73 mil millones de parametros totales, es viable ejecutarlo en GPUs consumer para pruebas de concepto, siempre que se resuelva la compatibilidad de la arquitectura MoE.
- Base para fine-tuning posterior: puede servir como punto de partida para experimentos de ajuste en dominios concretos dentro de un entorno de investigacion.
- Analisis de routers MoE: el parametro `route_scale` exportado permite inspeccionar el comportamiento del enrutamiento entre expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,73 mil millones de parametros en fp16 se requieren aproximadamente 5,5 GB solo para pesos; en cuantizacion de 8 bits unos 2,8 GB y en 4 bits unos 1,4 GB, mas overhead de activaciones y cache KV (estimaciones teoricas, no verificadas para esta arquitectura MoE).
- GPU recomendadas: no disponible en la documentacion; por tamano, una RTX 3090 o RTX 4090 (24 GB) seria suficiente en fp16, y GPUs con 8-12 GB podrian bastar en cuantizacion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB o superiores en cuantizacion; en fp16 en RTX 4090 o A100.
- Opciones de despliegue: vLLM mediante el plugin Loom (formato de export documentado); otras opciones como llama.cpp, Ollama o TGI no estan confirmadas para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loom-MOE-2B-Stage5a | 2,73 mil millones | no disponible | other | Hugging Face (0 descargas) |
| Qwen3.5-2B (modelo base) | ~2 mil millones (denso) | no disponible | segun Qwen | Hugging Face |
| Modelos MoE pequenos de referencia | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card practicamente vacia: no documenta datos de entrenamiento, idiomas, contexto ni evaluacion, lo que impide validar su calidad.
- Licencia "other" sin terminos explicitos: no se puede confirmar el uso comercial; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: no evaluado; al ser un checkpoint SFT de un modelo de 2B, la fiabilidad factografica es previsiblemente limitada.
- Sesgos conocidos: no documentados; heredables del modelo base Qwen3.5-2B y del dataset de SFT no especificado.
- Idiomas: no confirmados; no se garantiza soporte multilingue mas alla del que herede el modelo base.
- Arquitectura MoE personalizada: requiere el plugin de vLLM especifico del proyecto, lo que limita la portabilidad a otros motores de inferencia.
- Cero descargas y cero likes: sin validacion por parte de la comunidad; no recomendable como dependencia en produccion.
- Checkpoint de investigacion: la designacion "Stage-5a" y "arm A dl2" indica un estado experimental, no un modelo final pulido.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-Stage5a
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
