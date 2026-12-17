# novetic/nexus-o1

## Resumen

Novetic Nexus O1 es un modelo experimental de enrutamiento de peticiones publicado por Novetic en diciembre de 2026. No es un modelo generativo completo, sino un conjunto de cabezas de clasificacion (task heads) entrenadas sobre representaciones congeladas de ModernBERT-base de Answer.AI, orientadas a predecir etiquetas de herramienta, flujo de trabajo y decision a partir de una peticion de entrada.

El modelo se distribuye como un snapshot de investigacion con pesos en safetensors y un ejemplo de inferencia en CPU. El encoder base no se incluye en el repositorio: debe descargarse por separado desde `answerdotai/ModernBERT-base` en una revision concreta para reconstruir el modelo evaluado. El entrenamiento se genero de forma procedimental, por lo que las capacidades se limitan al dominio sintetico descrito por el autor.

Su relevancia es acotada: sirve como prueba de concepto de enrutamiento ligero con un encoder pequeno y bajo coste de inferencia, no como sustituto de un LLM para generacion de texto, razonamiento abierto o atencion al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-base congelado) con cabezas de clasificacion |
| Parametros totales | No disponible (solo se publican parametros y buffers de las cabezas; el encoder se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de ModernBERT-base, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible; el ejemplo usa safetensors en CPU sin cuantizacion declarada |
| Idiomas soportados | No disponibles; el autor advierte que las peticiones humanas y otros idiomas requieren pruebas separadas |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (incluye SHA256SUMS para verificacion de integridad; omite estado del optimizador) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` como encoder congelado y anade cabezas de tarea que predicen etiquetas de herramienta, flujo de trabajo y decision. El encoder no se entrena ni se distribuye en el repositorio de Novetic: se obtiene de forma independiente en la revision `8949b909ec900327062f0ebf497f51aef5e6f0c8`, y las cabezas publicadas reconstruyen el modelo evaluado junto con ese encoder exacto.

Las peticiones de entrenamiento se generaron de forma procedimental, es decir, sinteticamente. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La unica innovacion tecnica mencionada es una correccion en el manejo de espacios en blanco: segun el autor, sobre las primeras 96 peticiones sinteticas de test, el modelo paso de 60 aciertos en entradas perturbadas a 93 con espaciado original y 90 con espacios extra.

## Capacidades

- Clasificacion de peticiones en etiquetas de herramienta, flujo de trabajo y decision.
- Enrutamiento de solicitudes hacia herramientas o workflows predefinidos.
- Inferencia local en CPU mediante el ejemplo incluido en Python 3.12.
- Verificacion de integridad de pesos mediante SHA256SUMS.
- No se documenta generacion de texto libre, razonamiento multi-paso, codigo, matematicas, vision, audio ni modo thinking.
- No se documenta soporte de tool calling generativo ni de agentes: el modelo solo propone una decision, no ejecuta acciones.
- Capacidades multilingues no confirmadas; el autor indica que las peticiones humanas y otros idiomas necesitan pruebas separadas.

## Casos de uso

- Enrutamiento de peticiones internas: clasificar una solicitud entrante en una de varias herramientas o flujos predefinidos antes de pasarla a un sistema mayor, aprovechando que el modelo solo emite una etiqueta de decision.
- Filtrado previo en pipelines de automatizacion: usar la prediccion como primera capa de triaje para decidir si una peticion debe ir a un agente, a una herramienta concreta o a revision humana.
- Prueba de concepto de clasificadores ligeros en CPU: validar arquitecturas de cabezas sobre ModernBERT congelado sin coste de GPU, dado que el ejemplo corre localmente en CPU.
- Investigacion sobre robustez a perturbaciones: reproducir el experimento de espaciado en blanco (93 aciertos con espaciado original y 90 con espacios extra sobre 96 casos sinteticos) para estudiar sensibilidad del encoder a variaciones de formato.
- Generacion de datos sinteticos de enrutamiento: emplear el modelo como referencia para etiquetar peticiones generadas procedimentalmente en experimentos de investigacion.
- Evaluacion comparativa de encoders: usar las cabezas como banco de pruebas para medir si otro encoder congelado mejora la seleccion de herramienta frente a ModernBERT-base.
- Integracion como componente de decision en un sistema mayor: el modelo propone una decision que el sistema anfitrion debe validar y ejecutar, nunca de forma automatica.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Seleccion correcta de herramienta, 96 peticiones sinteticas, espaciado original | 93 |
| Seleccion correcta de herramienta, 96 peticiones sinteticas, espacios extra | 90 |
| Seleccion correcta de herramienta, 96 peticiones sinteticas, entradas perturbadas (version previa) | 60 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Los unicos datos son los del conjunto sintetico descrito por el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el ejemplo oficial corre en CPU, lo que indica que la inferencia con las cabezas y el encoder base cabe en memoria de sistema sin GPU dedicada.
- GPU recomendadas: no disponibles; no se documenta requisito de GPU.
- Cabe en GPU consumer: previsiblemente si, al tratarse de un encoder base y cabezas de clasificacion, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: ejemplo Python 3.12 con `huggingface_hub` y SafeTensors; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novetic/nexus-o1 | Cabezas de clasificacion sobre ModernBERT-base congelado | No disponible | No disponible | Apache 2.0 | Hugging Face, snapshot experimental |
| answerdotai/ModernBERT-base | Encoder transformer | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Modelos de enrutamiento basados en LLM generativo | LLM generativo | No disponible | No disponible | Variable | No disponible |

La comparativa con alternativas de enrutamiento basadas en LLM no esta disponible en la informacion proporcionada. El unico comparable directo documentado es el encoder base ModernBERT-base, del que Nexus O1 reutiliza las representaciones.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el propio autor indica que se requiere testing independiente antes de desplegarlo.
- Entrenado con peticiones generadas procedimentalmente; no hay evidencia de generalizacion a peticiones humanas reales.
- Idiomas distintos del usado en el entrenamiento no han sido probados; el autor lo advierte explicitamente.
- Riesgo de alucinacion en la etiqueta de decision: el modelo solo propone una decision y puede equivocarse; nunca debe ejecutarse su salida automaticamente.
- Los permisos deben aplicarse de forma independiente al modelo; la salida no debe interpretarse como autorizacion.
- La evaluacion se limita a 96 peticiones sinteticas, una muestra demasiado pequena para conclusiones de produccion.
- El encoder base no se incluye en el repositorio: hay que descargarlo en una revision concreta para reproducir el modelo evaluado.
- Licencia Apache 2.0: uso comercial permitido, pero deben conservarse los avisos de copyright de Answer.AI, LightOn y los contribuidores de ModernBERT.
- El paquete omite el estado del optimizador, por lo que no sirve para reanudar entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/nexus-o1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Revision del encoder usada en el ejemplo: `8949b909ec900327062f0ebf497f51aef5e6f0c8` (en el repositorio de ModernBERT-base)
