# Yuukitake/Fukidashi-MT-2B-VI

## Resumen

Fukidashi-MT-2B-VI es un modelo de traduccion especializado en traducir dialogos de manga al vietnamita, desarrollado por Yuukitake como parte del ecosistema Fukidashi (aplicacion de escritorio, servidor MCP y version movil). Se trata de un ajuste fino (LoRA fusionado a escala 0,50) del modelo base de Preferred Networks `pfnet/plamo-3-translate-2b`, que cuenta con aproximadamente 2.878 millones de parametros de pesos completos segun los metadatos del Hub.

El modelo se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M de 1.807.196.992 bytes (unos 1,8 GB), pensado para inferencia offline mediante llama.cpp a traves del endpoint `/completion` con la flag `--no-jinja`. Su proposito es actuar como traductor de respaldo para dialogos de manga (japones/ingles a vietnamita) en entornos sin conexion, de ahi su enfasis en tamano reducido y despliegue local.

Es relevante por combinar un modelo base de traduccion de Preferred Networks con un adaptador afinado especificamente sobre dialogos de manga, y por una licencia comunitaria restrictiva (PLaMo Community License) que limita el uso a entornos no comerciales con atribucion. No consta aun actividad en el Hub (0 descargas, 0 likes) ni idiomas declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base PLaMo-3 de Preferred Networks; detalles internos no disponibles) |
| Parametros totales | 2.878.595.584 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles en los metadatos; la model card menciona traduccion vietnamita/ingles/japones |
| Licencia | PLaMo Community License (no comercial, uso OSS con atribucion) |
| Formato de pesos | GGUF (llama.cpp), 1.807.196.992 bytes |
| Modelo base | pfnet/plamo-3-translate-2b |
| Ajuste fino | LoRA Fukidashi v3 de manga/dialogo, fusionado a escala 0,50 |
| SHA-256 | fb8da6c40d8a6c810b4fd77403195efe769024e3bc22fe5c135f0620dc4696d7 |
| Runtime recomendado | llama-server --no-jinja (endpoint /completion de PFML3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base PLaMo-3 en la informacion proporcionada. Los metadatos indican que el modelo derivado tiene aproximadamente 2,878 mil millones de parametros y se distribuye en formato GGUF cuantizado a Q4_K_M, lo que sugiere un transformer denso (no se menciona que sea MoE, SSM o hibrido).

El proceso de adaptacion conocido consiste en la fusion de un adaptador LoRA "Fukidashi v3" especializado en manga y dialogos, fusionado con el modelo base a una escala de 0,50. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas adicionales. La model card indica que el modelo esta pensado para funcionar mediante la API `/completion` de llama.cpp con la opcion `--no-jinja`.

## Capacidades

- Traduccion de dialogos de manga entre vietnamita, ingles y japones segun la descripcion de la model card.
- Modo conversacional (tag `conversational` en los metadatos).
- Inferencia completamente offline via llama.cpp.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- Uso previsto como traductor de respaldo en el ecosistema Fukidashi (desktop, MCP y movil).
- No se dispone de informacion sobre capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multi-step reasoning.

## Casos de uso

- Traduccion offline de dialogos de manga en dispositivos sin conexion: el modelo, en formato GGUF Q4_K_M de 1,8 GB, puede ejecutarse localmente en el cliente Fukidashi para traducir bocadillos (fukidashi) japoneses o ingleses a vietnamita sin depender de servicios en la nube.
- Integracion en Fukidashi Desktop: se usa como motor de traduccion de respaldo cuando no hay acceso a la API online, mediante el endpoint `/completion` de llama-server con `--no-jinja`.
- Servidor MCP de Fukidashi: el modelo puede exponerse a traves de `fukidashi-mcp` para que agentes o herramientas consuman traducciones de dialogo de manga de forma local.
- Version movil de Fukidashi: gracias a su peso contenido (1,8 GB) y la cuantizacion Q4_K_M, es candidato para ejecucion en dispositivos moviles o equipos con poca VRAM cuando no hay conectividad.
- Etiquetado y preprocesado de paginas de manga: puede utilizarse para pre-traducir dialogo y generar borradores que luego un editor humano revise.
- Prototipado de pipelines de traduccion de manga: su reducido tamano permite iterar rapidamente en local sobre lotes de dialogos sin incurrir en costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,8-2,5 GB para el archivo GGUF Q4_K_M en carga completa; el consumo real depende del backend y del contexto utilizado.
- GPU recomendadas: no se especifican en la informacion disponible; un modelo de ~2,9 mil millones de parametros en Q4_K_M cabe en GPUs de consumo sencillas (por ejemplo, cualquier GPU con 4 GB o mas de VRAM).
- Cabe en GPU de consumo: si, dado el tamano del archivo (~1,8 GB).
- Opciones de despliegue: llama.cpp (`llama-server --no-jinja`, endpoint `/completion` de PFML3); tambien puede usarse via llama-cpp segun los tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Fukidashi-MT-2B-VI | ~2,88 B | no disponible | GGUF Q4_K_M | PLaMo Community License (no comercial) | Publicado en Hub (0 descargas) |
| pfnet/plamo-3-translate-2b | no disponible (base de ~2 B) | no disponible | no disponible en esta ficha | PLaMo Community License | Modelo base de Preferred Networks |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion publica en la busqueda proporcionada sobre otros modelos comparables de traduccion de manga al vietnamita con formato GGUF similar.

## Limitaciones y advertencias

- Licencia restrictiva: PLaMo Community License permite uso OSS no comercial con atribucion; el uso comercial esta restringido y requiere revisar `NOTICE.txt` y los terminos de la licencia antes de integrarlo en productos comerciales.
- Modelo muy especializado: orientado a traduccion de dialogos de manga, por lo que no se recomienda para tareas generales de traduccion o generacion.
- Idiomas declarados en metadatos: no disponibles; la model card solo menciona vietnamita, ingles y japones, pero no se detalla cobertura oficial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de traduccion.
- Riesgo de alucinacion en traducciones de dialogos ambiguos o con contexto cultural especifico del manga.
- Al ser un LoRA fusionado a escala 0,50, el equilibrio entre el comportamiento del modelo base y el adaptador puede afectar a la fidelidad; conviene evaluar en un conjunto propio.
- No hay informacion sobre sesgos conocidos ni sobre el conjunto de datos de ajuste.
- La ejecucion depende de flags concretas (`--no-jinja`) y del endpoint `/completion` de PFML3, lo que puede limitar su compatibilidad con otros runtimes que esperan la API de chat.
- Estado temprano en el Hub: 0 descargas y 0 likes; no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/Yuukitake/Fukidashi-MT-2B-VI
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Documentacion de llama.cpp (llama-server): https://github.com/ggml-org/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
