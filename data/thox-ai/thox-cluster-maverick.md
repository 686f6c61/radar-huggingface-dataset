# Thox-ai/thox-cluster-maverick

## Resumen

thox-cluster-maverick es una distribucion configurada por Thox-ai del modelo Qwen3-235B-A22B de Alibaba Cloud, empaquetada para inferencia local en Ollama y para despliegues sobre MeshStack, la tecnologia de clustering dispositivo-a-dispositivo de THOX. No se trata de un modelo entrenado por THOX: los pesos son identicos a los de la distribucion upstream de Ollama (verificado por SHA-256 en la revision de release del 2026-10-31) y el trabajo del autor se limita a la configuracion de runtime, la capa de clustering y la documentacion.

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE): 235.000 millones de parametros totales con 22.000 millones activos por token. Se distribuye cuantizado en Q4_K_M (GGUF) con un tamano aproximado de 142 GB, lo que lo situa fuera del alcance de una GPU de consumo individual y lo orienta a despliegues multi-dispositivo o servidores de gran capacidad.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de empaquetado de un modelo frontera abierto para entornos on-premises donde los datos no pueden salir de la infraestructura, y documenta el ecosistema MeshStack/MagStack de THOX. Cabe senalar que la model card incluye una correccion explicita de afirmaciones previas (uptime del 99,99%, cifras de concurrencia, licencia MIT) que el autor retiro por carecer de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Qwen3-235B-A22B |
| Parametros totales | 235B |
| Parametros activos | 22B |
| Longitud de contexto | 128K tokens (num_ctx 131072 en la configuracion de Ollama; la cifra de 256K en la etiqueta latest es un artefacto de visualizacion segun el autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | 100+ (reportado en catalogo); la model card declara `en` como idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribucion Ollama); el repositorio de Hugging Face solo contiene la model card y una imagen, sin pesos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-235B-A22B: un transformer de mezcla de expertos con 235B parametros totales y 22B activos por token. THOX no entrena ni afina estos pesos; su aportacion es la configuracion de runtime (contexto servido a 131072 tokens), la capa de clustering MeshStack y la documentacion de empaquetado. Los pesos de la distribucion Ollama son byte-identicos a los de la distribucion upstream del proveedor, verificado por SHA-256.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. El repositorio de Hugging Face no contiene pesos: unicamente `hero-family.png` (1.033.354 bytes) y `.gitattributes` (1.561 bytes), con un tamano total de repo de 0,0 GB.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen3-235B-A22B.
- Capacidad de mezcla de expertos con 22B parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 235B.
- Ventana de contexto de 128K tokens en la configuracion servida, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte multilingue reportado de mas de 100 idiomas en catalogo, aunque la model card declara unicamente `en`.
- Despliegue local via Ollama con un unico comando (`ollama run Thox-ai/thox-cluster-maverick`).
- Orquestacion distribuida multi-dispositivo mediante MeshStack (componente separado de la descarga del modelo).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Analisis de documentos empresariales en infraestructura local: la ventana de 128K tokens permite procesar informes extensos, contratos o expedientes completos sin que los datos abandonen las instalaciones.
- Sintesis de investigacion y trabajo estrategico on-premises: equipos que manejan informacion sensible pueden ejecutar el modelo en servidores propios, alineado con el uso previsto declarado por el autor.
- Evaluacion de modelos abiertos de clase frontera en grandes organizaciones: permite a un equipo de plataforma probar un MoE de 235B en su propio hardware antes de comprometerse con un despliegue mayor.
- Trabajo de conocimiento multi-equipo con requisitos de confidencialidad: el modelo sirve como backend de texto para herramientas internas donde la politica de datos prohibe APIs externas.
- Despliegue distribuido en cluster de dispositivos: mediante MeshStack, el modelo puede repartirse entre varios nodos, un escenario pensado para el hardware ThoxNova con conectividad MagStack.
- Prototipado de asistentes de texto en Ollama: el comando de ejecucion directa facilita pruebas rapidas de prompts y flujos de generacion antes de pasar a un servidor de inferencia dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira explicitamente cualquier cifra de rendimiento, throughput, latencia, concurrencia, uptime o ahorro de costes, indicando que no existe evidencia de despliegue de THOX que las respalde.

## Requisitos de hardware

- VRAM estimada: el artefacto Q4_K_M ocupa aproximadamente 142 GB, por lo que la inferencia completa requiere del orden de 142 GB o mas de memoria agregada entre GPU y RAM del sistema.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un despliegue en un solo nodo exigiria configuraciones multi-GPU de clase A100/H100; no se especifican modelos concretos.
- GPU de consumo: no cabe en una RTX 4090 ni en ninguna GPU de consumo individual por el tamano del artefacto cuantizado.
- Opciones de despliegue: Ollama (via oficial documentada) y orquestacion distribuida con MeshStack (componente separado). No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no disponibles; el autor no reclama cifras de rendimiento para esta release.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-cluster-maverick | 235B | 22B | 128K | Apache 2.0 | Ollama (GGUF Q4_K_M); HF solo model card |
| Qwen3-235B-A22B (upstream) | 235B | 22B | 128K (segun configuracion) | Apache 2.0 | Hugging Face y Ollama upstream |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es contra el propio modelo base: los pesos son identicos, de modo que la diferencia se reduce al empaquetado, la configuracion de contexto y la capa MeshStack. No se dispone de datos de benchmarks que permitan comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- THOX no ha entrenado los pesos: cualquier limitacion del Qwen3-235B-A22B upstream aplica integramente a esta distribucion.
- La model card corrige afirmaciones previas sin respaldo: uptime del 99,99%, cifras de concurrencia y una licencia MIT incorrecta. Tratar con cautela cualquier material de marketing del ecosistema THOX que no este verificado.
- El repositorio de Hugging Face no contiene pesos (0,0 GB): la descarga real se realiza desde Ollama, no desde Hugging Face.
- El autor declara `en` como idioma, aunque el catalogo reporta 100+ idiomas; no hay evaluacion multilingue publicada para esta distribucion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta release.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero los pesos siguen gobernados por los terminos upstream del modelo base; conviene verificar la licencia del Qwen3-235B-A22B antes de produccion.
- La orquestacion MeshStack es un componente separado de la descarga del modelo y no esta incluida en este repositorio; las solicitudes de patente estan en preparacion segun el autor.
- Sin benchmarks, throughput ni latencia publicados: no es posible estimar el rendimiento en produccion a partir de la informacion disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-maverick
- Build ejecutable en Ollama: https://ollama.com/Thox-ai/thox-cluster-maverick
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Ecosistema THOX: https://thox.ai
