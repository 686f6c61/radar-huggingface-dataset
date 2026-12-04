# Symbiosis-Robotics/HUMANO-models

## Resumen

HUMANO-models es un repositorio de checkpoints de referencia (baseline) para el sistema HUMANO, un conjunto de modelos de politica (policy models) orientados a robotica y control visomotor. El repositorio lo publica la organizacion Symbiosis-Robotics y contiene conversiones sin perdida de los checkpoints originales de NVIDIA/HUMANO, empaquetados en el formato que consume starVLA, un framework de entrenamiento e inferencia de modelos vision-language-action (VLA). Los pesos originales proceden del modelo GR00TN17 de NVIDIA, un modelo de robotica generalista.

El repositorio no contiene un modelo de lenguaje generativo al uso, sino un conjunto de ocho "suites" de checkpoints (basic, condition, goal, long, movement, object, spatial y advanced) que representan distintas configuraciones o tareas de un mismo backbone VLA. Cada suite se ofrece en dos formatos: el original (`<suite>/gr00t`) y una conversion lossless para starVLA (`<suite>/gr00t-starvla`), con precision de almacenamiento bfloat16 (float32 en advanced) y preservacion exacta de los 1031 tensores de origen.

La relevancia actual del repositorio es de infraestructura: facilita la integracion del modelo HUMANO GR00TN17 en el ecosistema starVLA (integracion upstream pendiente), permite entrenamiento e inferencia equivalentes al original y valida la conversion mediante comprobaciones de inferencia sobre muestras reales. El tamano del repositorio (157,7 GB) refleja la acumulacion de multiples suites y formatos, no un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en backbone Cosmos-Reason2-2B; no se detalla la arquitectura interna completa |
| Parametros totales | no disponible (el backbone declarado es Cosmos-Reason2-2B, aproximadamente 2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se almacenan en bfloat16 (float32 en la suite advanced) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con config.yaml y dataset_statistics.json) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma vision-language-action: combina un backbone vision-language (Cosmos-Reason2-2B, de NVIDIA) con cabezas de politica que producen acciones de robot a partir de observaciones visuales e instrucciones. El repositorio solo requiere de Cosmos-Reason2-2B los activos de configuracion, tokenizer y procesador de imagenes (revision `9ce19a195e423419c349abfc86fd07178b230561`); no necesita los pesos base de Cosmos. La arquitectura nativa y los metadatos de preprocesamiento se incrustan en `config.yaml`, y las estadisticas de normalizacion en `dataset_statistics.json`.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card detalla el proceso de conversion: cada exportacion preserva los 1031 tensores de origen con valores, formas, dtype y pesos atados exactos, y se valida mediante inferencia sobre muestras reales (error 0 en basic y condition), pasos de entrenamiento oficiales, guardado/recarga y actualizacion con optimizador nuevo. Se advierte que el entrenamiento actual usa preprocesamiento de imagen determinista y continuacion con optimizador nuevo; no se reproducen el aumento aleatorio de imagen nativo ni la reanudacion completa del estado del optimizador.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales e instrucciones (control visomotor).
- Variantes por suite orientadas a distintas tareas: basic, condition, goal, long, movement, object, spatial y advanced.
- Integracion con el framework starVLA para entrenamiento e inferencia (`baseframework.from_pretrained`).
- Inferencia equivalente al original mediante `PolicyServerWrapper(..., use_bf16=True)`.
- Soporte de pesos atados y serializacion bajo todos los nombres requeridos.
- Capacidades de lenguaje, razonamiento o tool calling: no disponibles (el repositorio no documenta un modelo conversacional).

## Casos de uso

- Investigacion en robotica generalista: usar los checkpoints como linea base (baseline) para comparar nuevas politicas VLA sobre las mismas suites y condiciones.
- Entrenamiento con starVLA: cargar `final_model/model.safetensors` con `baseframework.from_pretrained` para continuar el entrenamiento o hacer fine-tuning sobre tareas concretas.
- Evaluacion de tareas de manipulacion: las suites object, spatial y movement permiten evaluar el modelo en escenarios de interaccion con objetos y razonamiento espacial.
- Planificacion de horizonte largo: la suite long sirve para experimentos de control con horizontes temporales extendidos.
- Reproducibilidad de resultados: la conversion lossless garantiza que la inferencia en starVLA coincida con la del checkpoint original de NVIDIA, util para replicar experimentos.
- Integracion en pipelines de robotica simulada: desplegar el modelo como servidor de politica (`PolicyServerWrapper`) para conectar un simulador o un robot real con el controlador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validaciones de conversion (error de inferencia 0 en basic y condition, coincidencia exacta de tensores en el resto) y advierte explicitamente que estas comprobaciones no son evaluaciones de tasa de exito por suite.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el backbone declarado (Cosmos-Reason2-2B) en bfloat16 requiere del orden de 4-5 GB solo para pesos, mas overhead de activaciones y del servidor de politica; el repositorio completo ocupa 157,7 GB en disco por acumular ocho suites y dos formatos.
- GPU recomendadas: no disponibles. Para un backbone de ~2B en bf16, una GPU con 16-24 GB (RTX 4090, A100 40 GB) seria suficiente en teoria, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si, en funcion del backbone, pero no verificado en la informacion disponible.
- Opciones de despliegue: starVLA (`baseframework.from_pretrained`, `PolicyServerWrapper`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLA de robotica) con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio es una coleccion de checkpoints de referencia, no un modelo unico listo para produccion; requiere el framework starVLA y el backbone Cosmos-Reason2-2B para funcionar.
- La integracion en starVLA esta pendiente de upstream; el autor la describe como trabajo en curso.
- El acceso a los activos de Cosmos-Reason2-2B esta restringido (repositorio con gating); hay que solicitar acceso o configurar `framework.backbone_path` a un directorio local autorizado. La carga directa online de estos activos no esta verificada.
- No se reproducen el aumento aleatorio de imagen nativo ni la reanudacion completa del estado del optimizador durante el entrenamiento.
- La suite advanced se guarda en float32, lo que duplica el espacio frente a bfloat16.
- No hay datos publicados de sesgos, alucinacion, cobertura idiomatica ni evaluaciones de tasa de exito.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del backbone Cosmos-Reason2-2B, que puede tener terminos propios.
- Las validaciones reportadas son de conversion y equivalencia tensorial, no de rendimiento real en tareas de robotica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Symbiosis-Robotics/HUMANO-models
- Backbone Cosmos-Reason2-2B (NVIDIA): https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Repositorio de referencia del proyecto HUMANO (NVIDIA): no disponible en la informacion proporcionada
- Framework starVLA: no disponible en la informacion proporcionada
