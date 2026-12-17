# UGREENDEV/RK1828-LLM-Qwen3.5-9B

## Resumen

RK1828-LLM-Qwen3.5-9B es una cuantizacion del modelo Qwen3.5-9B de Alibaba (Qwen team) preparada por UGREENDEV para ejecutarse en el chip NPU RK1828 de Rockchip. El repositorio no contiene pesos en formato estandar de PyTorch o GGUF, sino un paquete de despliegue en formato RKNN (runtime v1.1.0) con pesos cuantizados a w4a16 y cache KV en int4, dividido en dos segmentos de 8 nucleos NPU cada uno.

El modelo resuelve el problema de ejecutar un LLM de 9B parametros en hardware embebido de bajo consumo (el SoC RK1828) con una ventana de contexto muy larga: 112.640 tokens por segmento (aproximadamente 110k). Es relevante porque demuestra que es posible llevar modelos de la familia Qwen 3.5 a dispositivos edge con cuantizacion agresiva (4 bits en pesos y en KV cache) sin salir del ecosistema Rockchip.

La ficha se centra en el artefacto publicado (configuracion `Qwen3.5-9B-w4a16-8-112640-normal-kv-int4-2cards`), ya que el modelo base Qwen3.5-9B no esta documentado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 9B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 112.640 tokens por segmento (llm_seg0 y llm_seg1) |
| Tipos de cuantizacion | Pesos w4a16; KV cache int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), no safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo Qwen3.5-9B de Qwen, adaptada al runtime RKNN v1.1.0 para el chip RK1828. La configuracion publicada divide el modelo en dos segmentos (`llm_seg0` y `llm_seg1`), cada uno con 8 nucleos NPU y pesos w4a16 (4 bits de peso, 16 bits de activacion). La cache KV se almacena en int4, lo que permite sostener una ventana de 112.640 tokens por segmento con un consumo de memoria reducido.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) ni sobre innovaciones tecnicas especificas mas alla de la cuantizacion w4a16 y la gestion de KV cache en int4. Tampoco se documenta si el modelo base emplea arquitectura MoE o densa, ni si incorpora modos de razonamiento extendido.

## Capacidades

- Generacion de texto y comprension de lenguaje natural (el repositorio se describe como "text-only language model component").
- Conversacion multi-turno (tag `conversational`).
- Ventana de contexto muy larga: hasta 112.640 tokens por segmento, adecuada para documentos extensos.
- Ejecucion en NPU RK1828 con dos segmentos en paralelo (16 nucleos NPU en total).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivo edge: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (110k tokens) ejecutandose localmente en un SoC RK1828, sin depender de la nube.
- Analisis de documentos extensos en local: gracias a la ventana de 112.640 tokens, es viable resumir o consultar manuales, contratos o informes largos directamente en el dispositivo.
- Procesamiento de lenguaje en kioscos o terminales industriales: el bajo consumo del NPU RK1828 permite integrar generacion de texto en equipos con restricciones termicas y de energia.
- Privacidad de datos en aplicaciones sensibles: al ejecutarse en hardware local, los textos no salen del dispositivo, lo que resulta adecuado para entornos sanitarios, legales o corporativos.
- Prototipado de aplicaciones de IA generativa en hardware Rockchip: el paquete RKNN con checksums SHA-256 y configuracion versionada facilita la integracion en pipelines de despliegue embebido.
- Evaluacion comparativa de cuantizacion w4a16/int4-KV: util para investigadores que quieran medir el impacto de la cuantizacion agresiva en tareas de generacion de texto sobre NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chip NPU RK1828 de Rockchip, con 2 segmentos de 8 nucleos NPU cada uno (16 nucleos en total).
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM estimada: no disponible en la informacion proporcionada; el repo ocupa 7,1 GB, lo que da una referencia del espacio en disco necesario.
- No es ejecutable en GPU consumer (RTX 4090, etc.) en el formato publicado: los pesos estan en RKNN, no en safetensors ni GGUF.
- Opciones de despliegue: exclusivamente el runtime RKNN sobre RK1828; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK1828-LLM-Qwen3.5-9B (este) | 9B | 112.640 tokens/segmento | RKNN w4a16, KV int4 | Apache 2.0 | NPU RK1828 |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | safetensors (estandar) | Apache 2.0 | GPU/CPU generica |
| Alternativas edge de 7-9B en GGUF | ~7-9B | variable | GGUF | variable | CPU/GPU consumer |

El modelo base Qwen3.5-9B es la referencia directa; la diferencia principal es el formato RKNN y la cuantizacion w4a16 con KV int4 para NPU. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona en el chip RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a otras plataformas sin reconversion.
- Es obligatorio usar conjuntamente todos los ficheros de la configuracion seleccionada y verificar los checksums SHA-256 antes del despliegue.
- La cuantizacion w4a16 y la KV cache en int4 pueden degradar la calidad respecto al modelo base en tareas de razonamiento o generacion larga; no se han publicado evaluaciones al respecto.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE incluido en el repositorio.
- El modelo se describe como "text-only"; no se documentan capacidades multimodales.
- El numero de descargas (274) y likes (0) sugiere un artefacto poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentacion de configuracion (ingles): `Qwen3.5-9B-w4a16-8-112640-normal-kv-int4-2cards/README.md` dentro del repositorio
- Documentacion de configuracion (chino): `Qwen3.5-9B-w4a16-8-112640-normal-kv-int4-2cards/README_CN.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
