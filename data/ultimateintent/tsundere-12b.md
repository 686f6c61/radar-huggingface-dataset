# UltimateIntent/TSUNDERE-12B

## Resumen

TSUNDERE-12B es un modelo de generacion de texto de 12.900 millones de parametros derivado de la familia Gemma 4 de Google, publicado por el usuario UltimateIntent en Hugging Face. Se trata de un ajuste fino orientado a roleplay y personajes conversacionales, construido sobre el checkpoint `huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated`, que a su vez es una version "abliterated" (con los mecanismos de rechazo atenuados mediante edicion de pesos) del modelo instructivo Gemma 4 de 12B con cuantizacion QAT.

El modelo incorpora tecnicas de edicion de modelos como activation steering, orientadas a modelar una personalidad concreta (el arquetipo "tsundere") y a habilitar contenido de roleplay y conversacional adulto. La model card lo etiqueta explicitamente como experimental y "not-for-all-audiences". Se distribuye unicamente en formato GGUF para su uso con llama.cpp, lo que lo hace desplegable en hardware de consumo.

Su relevancia es acotada: con 33 descargas y 0 likes en el momento de la consulta, es un experimento de nicho mas que un modelo de proposito general. Resulta interesante como ejemplo de personalizacion extrema de un modelo base mediante edicion de activaciones y abliteration, pero no esta pensado para tareas de produccion generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), derivado de un checkpoint abliterated |
| Parametros totales | 12.913.983.536 (~12,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo pesa 87,1 GB, lo que sugiere multiples niveles de cuantizacion; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 de 12B, un transformer decoder-only, en su variante instructiva con cuantizacion aware training (QAT) a Q4_0 y posteriormente "desquantizada" y sometida a abliteration por huihui-ai. Sobre esa base, UltimateIntent aplica tecnicas de edicion de modelo (activation steering y edicion de pesos) para inducir un perfil de personalidad concreto y relajar los filtros de contenido.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino especifico de TSUNDERE-12B. La model card no documenta el proceso de entrenamiento mas alla de las etiquetas (activation-steering, model-editing, personality, abliteration).

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay e interpretacion de personajes.
- Modelado de personalidad especifico (arquetipo tsundere) mediante steering de activaciones.
- Contenido conversacional adulto y erotico (ERP), segun las etiquetas del autor.
- Funcionamiento local mediante llama.cpp en formato GGUF.
- Capacidades heredadas del modelo base Gemma 4 instructivo (razonamiento general, codigo, matematicas), aunque no documentadas ni verificadas para este ajuste.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Roleplay conversacional de personajes: el ajuste de personalidad y el steering de activaciones permiten mantener un tono y caracter consistentes en dialogos largos, adecuado para aplicaciones de entretenimiento e interpretacion de personajes.
- Prototipado de chatbots de ficcion interactiva: util para escritores y disenadores de juegos que necesiten un personaje con voz propia ejecutandose en local.
- Investigacion sobre edicion de modelos: sirve como caso de estudio de activation steering y abliteration aplicados a un modelo instructivo de 12B.
- Experimentacion con contenido creativo para adultos: el modelo esta etiquetado para ERP y roleplay sin restricciones, dentro de un entorno controlado y con las advertencias legales oportunas.
- Pruebas de inferencia local en GGUF: permite evaluar el comportamiento de un 12B cuantizado en hardware de consumo con llama.cpp.
- Comparacion de tecnicas de personalizacion: util para investigadores que comparen ajuste fino clasico frente a edicion de activaciones sobre una misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un modelo de ~12,9B en GGUF, una cuantizacion Q4 ronda los 7-8 GB de pesos, Q5 en torno a 9 GB y Q8 cerca de 13-14 GB, mas overhead de contexto (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponibles en la informacion; por tamano, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) manejarian comodamente cuantizaciones Q4-Q8. Para Q8 con contexto largo seria preferible una A100 o H100.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 12-24 GB segun el nivel de cuantizacion (no confirmado por el autor).
- Opciones de despliegue: llama.cpp (formato nativo del repo), y por extension Ollama o servidores compatibles con GGUF; vLLM y TGI no aplican directamente al formato GGUF distribuido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUNDERE-12B | ~12,9B | no disponible | Roleplay / personalidad (GGUF) | Apache 2.0 | Hugging Face (GGUF) |
| Modelo base huihui-ai Gemma 4 12B abliterated | ~12,9B | no disponible | Instructivo sin filtros | segun base | Hugging Face |
| Gemma 4 12B instructivo (original) | ~12,9B | no disponible | Proposito general | Gemma terms | Hugging Face / Google |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta como tal; no hay garantias de estabilidad ni de calidad en produccion.
- Contenido para adultos: las etiquetas not-for-all-audiences, nsfw y erp implican que puede generar contenido sexual o sensible; requiere control de acceso y filtrado en despliegues publicos.
- Abliteration: la atenuacion de los mecanismos de rechazo reduce las salvaguardas del modelo base, aumentando el riesgo de respuestas inapropiadas o daninas.
- Alucinacion: al ser un ajuste de roleplay, la fidelidad factual no esta garantizada ni evaluada.
- Idiomas y contexto: no declarados; no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado y el uso de la base Gemma pueden estar sujetos a terminos adicionales de Google; conviene revisarlos antes de un despliegue comercial.
- Sesgos: no documentados; heredados potencialmente del modelo base y del dataset de ajuste, sin evaluacion publicada.
- Madurez: 33 descargas y 0 likes indican escasa validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UltimateIntent/TSUNDERE-12B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- Repositorio llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
