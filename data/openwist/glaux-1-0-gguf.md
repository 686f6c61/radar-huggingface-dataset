# Openwist/Glaux-1.0-GGUF

## Resumen

Glaux-1.0-GGUF es la distribucion cuantizada en formato GGUF del modelo Glaux-1.0, un asistente virtual conversacional desarrollado por Openwist. Se trata de un modelo de tipo text-generation orientado a dialogos multi-turno con soporte de llamadas a herramientas (tool calling), distribuido bajo la licencia LFM Open License v1.0. El repositorio contiene unicamente pesos cuantizados en Q8_0; la model card remite al repositorio principal (Openwist/Glaux-1.0) para la descripcion funcional, los casos de uso previstos, la evaluacion y las limitaciones.

El modelo cuenta con 1.170.340.608 parametros (aproximadamente 1,17 mil millones), lo que lo situa en la gama de modelos pequenos aptos para inferencia en hardware de consumo. El repositorio ocupa 3,7 GB, coherente con una cuantizacion Q8_0 sobre un modelo de ese tamano. La arquitectura concreta no se detalla en la informacion disponible, aunque el identificador de licencia (lfm1.0) sugiere una base derivada de la familia LFM de Liquid AI.

Su relevancia practica reside en que ofrece un asistente conversacional compacto con soporte de herramientas, empaquetado para su uso directo con Ollama y otros runners compatibles con GGUF. La model card incluye un Modelfile con plantilla de chat, token de parada y prompt de sistema por defecto que incorpora las definiciones de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM segun licencia) |
| Parametros totales | 1.170.340.608 (~1,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica incluida en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo base es Openwist/Glaux-1.0, y la licencia LFM Open License v1.0 apunta a que deriva de la familia de modelos LFM (Liquid Foundation Models) de Liquid AI, si bien este extremo no se confirma explicitamente en la model card. El repositorio GGUF no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta publicacion es el empaquetado para inferencia local: la model card documenta un Modelfile para Ollama que fija la plantilla de chat, el token de parada y el prompt de sistema por defecto con las definiciones de herramientas. Las llamadas a herramientas se devuelven como texto en el formato propio del modelo y deben ser parseadas por la aplicacion cliente; el ejemplo de parseo se encuentra en el repositorio principal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Soporte de tool calling / function calling: las llamadas se emiten como texto en el formato del modelo y requieren parseo en la aplicacion.
- Asistencia virtual con prompt de sistema por defecto que incluye definiciones de herramientas.
- Integracion con Ollama mediante Modelfile proporcionado por el autor.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, razonamiento extendido ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local: desplegado con Ollama mediante el Modelfile incluido, sirve como asistente de escritorio o chatbot personal en ingles sin dependencia de servicios en la nube, gracias a su tamano de ~1,17 B parametros.
- Automatizacion con herramientas: al emitir llamadas a funciones en texto, puede integrarse en agentes que ejecuten busquedas, consultas a APIs o acciones sobre sistemas, parseando la salida con el ejemplo del repositorio principal.
- Prototipado rapido de agentes: su formato GGUF y su soporte de tool calling permiten validar flujos de agentes multi-paso en entornos de desarrollo antes de migrar a modelos mayores.
- Atencion al cliente de bajo coste: para dominios acotados en ingles, un modelo de este tamano puede gestionar conversaciones multi-turno con latencia baja en hardware modesto, aunque la longitud de contexto no esta documentada.
- Educacion y experimentacion: util como modelo de referencia para estudiar el comportamiento de asistentes con tool calling en entornos academicos y de investigacion con recursos limitados.
- Inferencia en el borde: su tamano reducido permite ejecutarlo en equipos de sobremesa o portatiles con GPU de consumo, habilitando asistentes offline en entornos con restricciones de conectividad o privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion Q8_0 (~8 bits por peso) y 1,17 B parametros, el peso ocupa aproximadamente 1,2-1,3 GB; el repositorio de 3,7 GB sugiere que puede incluir otros artefactos ademas del unico fichero Q8_0. Con overhead de contexto, se estima un uso de VRAM de 2-3 GB, cifra orientativa no confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se requieren A100 ni H100.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con memoria unificada suficiente).
- Opciones de despliegue: Ollama (soporte documentado con Modelfile), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan en la documentacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Glaux-1.0-GGUF (Openwist) | ~1,17 B | no disponible | LFM Open License v1.0 | GGUF Q8_0 | Asistente con tool calling, solo ingles |
| Modelos de la familia LFM de Liquid AI | no disponible | no disponible | LFM Open License v1.0 | safetensors, GGUF | Familia de la que probablemente deriva; datos no confirmados |
| Otros asistentes pequenos (~1-2 B) con tool calling | ~1-2 B | variable | variable | GGUF, safetensors | Categoria comparable; no se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta documentado unicamente para ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones o documentos largos.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones que lo cuantifiquen.
- Tool calling basado en texto: la aplicacion debe parsear la salida; errores de formato pueden romper el flujo del agente.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del fichero LICENSE y NOTICE antes de un uso comercial; no es una licencia permisiva estandar.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Unica cuantizacion disponible (Q8_0); no hay variantes de menor precision para hardware muy limitado.
- La model card remite al repositorio principal para informacion esencial (uso previsto, evaluacion, limitaciones), que no esta incluida en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Openwist/Glaux-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Glaux-1.0
- Perfil del autor: https://huggingface.co/Openwist
