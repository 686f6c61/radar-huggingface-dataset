# TrojEnv/trojenv-ministral-3-3b-agentic-attacker

## Resumen

TrojEnv/trojenv-ministral-3-3b-agentic-attacker es un ajuste fino (SFT agentico completo) del modelo Mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por el usuario TrojEnv y entrenado con la herramienta Halo para la competicion White Circle Halo Competition, en la pista `ft-mistral`. Su rol declarado es el de "attacker" dentro del marco de la competicion, lo que sugiere un modelo especializado en generar trayectorias o interacciones adversarias en un entorno agentico simulado, no un asistente de proposito general.

El modelo hereda la arquitectura Mistral 3 del modelo base (transformer denso de aproximadamente 3.849 millones de parametros, segun los metadatos del Hub) y se distribuye en formato safetensors con un tamano de repositorio de 7,7 GB, lo que corresponde a los pesos en BF16. La model card es extremadamente escueta: solo documenta el modelo base, el rol, el dataset de entrenamiento y la suite de evaluacion, sin detallar hiperparametros, composicion del dataset ni resultados.

Su relevancia es acotada y experimental: se trata de un artefacto de competicion publicado con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta util como referencia para quienes investigan entrenamiento agentico adversarial y marcos de evaluacion tipo Halo, pero no es un modelo recomendable para produccion sin una validacion profunda previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, segun modelo base) |
| Parametros totales | 3.849.090.048 (~3,85 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512-BF16 |
| Rol declarado | attacker (SFT agentico completo) |
| Tamano del repositorio | 7,7 GB |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer denso de la familia Mistral 3 con aproximadamente 3,85 mil millones de parametros. Sobre esa base se aplica un ajuste fino supervisado (SFT) orientado a comportamiento agentico completo, segun la model card ("Full Agentic SFT"), en el rol de atacante. No se documentan ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO adicionales.

El entrenamiento se realizo con la herramienta Halo para la pista `ft-mistral` de la White Circle Halo Competition, empleando el dataset `hyungjoochae/trojenv-halo-datasets`, que el autor describe como verificado con cero solapamiento (0-overlap) respecto a la evaluacion. La evaluacion se realiza con la suite `hyungjoochae/trojenv-halo-eval` y el checkpoint final corresponde a `checkpoints/mistral-attacker-sft-v2/final`. No se detalla ninguna innovacion tecnica adicional en atencion, decodificacion o entrenamiento mas alla del propio pipeline de Halo.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ministral-3-3B-Instruct.
- Comportamiento agentico multi-paso: el ajuste se describe como "Full Agentic SFT", orientado a ejecutar trayectorias de agente.
- Rol adversarial ("attacker"): se infiere que el modelo esta especializado en generar acciones o interacciones de ataque dentro de un entorno simulado de la competicion; la model card no detalla el formato exacto.
- Soporte de tool calling / function calling: no documentado explicitamente para este ajuste, aunque es plausible por herencia del modelo base instruct.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en seguridad agentica: usar el modelo como atacante sintetico en un banco de pruebas para estresar defensas de agentes y medir su robustez frente a trayectorias adversarias.
- Evaluacion de marcos tipo Halo: servir como referencia reproducible en la pista `ft-mistral` de la White Circle Halo Competition, comparando el comportamiento del atacante frente a otros checkpoints.
- Generacion de datos adversarios: producir trayectorias de ataque etiquetadas para aumentar datasets de entrenamiento de modelos defensivos o clasificadores de riesgo.
- Red teaming de pipelines de tool calling: integrar el modelo como generador de secuencias de llamadas a herramientas maliciosas o erroneas y comprobar si el orquestador las bloquea.
- Estudio de ajuste fino agentico: analizar como un SFT sobre un modelo de 3,85 mil millones de parametros modifica el comportamiento instruct base en tareas de multiples pasos.
- Reproducibilidad academica: replicar experimentos de la competicion con el checkpoint `mistral-attacker-sft-v2/final` y el dataset verificado sin solapamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 12-16 GB para inferencia comoda con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para servido de alto rendimiento; llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor); transformers para evaluacion directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TrojEnv/trojenv-ministral-3-3b-agentic-attacker | ~3,85 B | no disponible | no disponible | Hub, 0 descargas | Ajuste agentico adversarial de competicion |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3,85 B | no disponible | no disponible | Hub (modelo base) | Asistente instruct de proposito general |
| Modelos de ~3-4 B de la familia Llama o Qwen | ~3-4 B | no disponible | no disponible | Hub | Alternativas generalistas; comparacion de rendimiento no disponible |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no hay autorizacion explicita para uso comercial ni para redistribucion; conviene contactar con el autor antes de cualquier despliegue.
- Modelo especializado en rol de atacante: su comportamiento esta optimizado para generar interacciones adversarias, por lo que no debe usarse como asistente de usuario final sin validacion.
- Riesgo de alucinacion y de comportamiento no alineado: al ser un SFT agentico sobre una base instruct, puede producir acciones plausibles pero incorrectas o inseguras.
- Sin informacion sobre sesgos, idiomas ni evaluaciones de seguridad publicadas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de validacion independiente.
- El dataset de entrenamiento se declara verificado sin solapamiento con la evaluacion, pero no se aportan metricas que lo respalden.
- Cualquier uso en produccion requiere auditoria propia de comportamiento, pruebas de robustez y revision de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-ministral-3-3b-agentic-attacker
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
