# tekneenes/CyberSec-Bilge-9B-v1-GGUF

## Resumen

CyberSec-Bilge-9B-v1-GGUF es la version cuantizada en formato GGUF del modelo base CyberSec-Bilge-9B-v1, desarrollado por el usuario tekneenes y publicado en Hugging Face. Se trata de un modelo de lenguaje de 9.031.693.312 parametros (aproximadamente 9B) orientado a ciberseguridad, con soporte para turco (tr) e ingles (en), etiquetado como compatible con Qwen3 y disenado para su uso con llama.cpp y Ollama.

El modelo se distribuye bajo la licencia bilge-community-1.0, vinculada al dominio bilge.gov.tr, y cuenta con dos builds GGUF principales: Q4_K_M (~5,15 GiB) para equipos con 8-16 GB de RAM y Q8_0 (~8,94 GiB) para sistemas con 16 GB o mas. Su relevancia actual radica en ofrecer una alternativa local, ejecutable en hardware de consumo, para tareas de analisis de seguridad y generacion de informes tecnicos en un contexto linguistico turco-ingles.

La ficha se elabora a partir de los metadatos del Hub y de la model card del autor; no se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como compatible con Qwen3) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (~5,15 GiB), Q8_0 (~8,94 GiB) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura concreta del modelo base, mas alla de la etiqueta `qwen3` que indica que deriva o es compatible con la familia Qwen3. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El unico dato tecnico relevante aportado por el autor es una recomendacion de inferencia: mantener `repeat_penalty` en 1.0 para tareas de codigo y factuales, o en 1.02 para informes largos de SOC/MITRE, evitando valores de 1.1 o superiores. Esta indicacion sugiere que el modelo puede degradarse en coherencia o repetirse si se aplica una penalizacion de repeticion agresiva.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Orientacion declarada a ciberseguridad, con enfasis en informes de SOC y marcos MITRE.
- Soporte de cuantizacion GGUF para ejecucion local con llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de codigo y reasoning: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo de pensamiento: no disponible.

## Casos de uso

- Analisis de alertas en un SOC: el modelo puede redactar resumenes y notas de triaje en turco o ingles a partir de alertas textuales, ejecutandose en local con Ollama mediante el build Q4_K_M, lo que permite desplegarlo en estaciones de trabajo sin GPU dedicada.
- Generacion de informes tecnicos MITRE ATT&CK: con `repeat_penalty` en 1.02, el modelo puede producir borradores de informes largos estructurados por tacticas y tecnicas, utiles como punto de partida para analistas humanos.
- Asistente de documentacion de seguridad en entornos con soberania de datos: al ejecutarse en local con llama.cpp, evita el envio de informacion sensible a APIs externas, algo relevante en entornos regulados.
- Soporte bilingue turco-ingles para equipos mixtos: el modelo puede traducir o reformular hallazgos tecnicos entre ambos idiomas en un flujo de trabajo de analisis.
- Prototipado de chatbots de concienciacion en ciberseguridad: el build Q4_K_M cabe en portatiles con 8-16 GB de RAM (incluido Apple Silicon), lo que facilita demos y formacion interna.
- Integracion en pipelines de revision de configuraciones: el modelo puede comentar fragmentos de configuracion o politicas de seguridad en texto, aunque sin garantias de tool calling ni de ejecucion de acciones.
- Evaluacion comparativa de modelos cuantizados: el par Q4_K_M/Q8_0 permite medir el impacto de la cuantizacion en tareas de seguridad antes de adoptar el modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,15 GiB para Q4_K_M y 8,94 GiB para Q8_0, segun el autor.
- GPU recomendadas: no disponible. El autor orienta el Q4_K_M a portatiles con 8-16 GB de RAM (Apple Silicon, Ollama, LM Studio) y el Q8_0 a sistemas con 16 GB o mas.
- Cabe en GPU de consumo: el build Q4_K_M es apto para equipos con 8-16 GB de memoria unificada o RAM; el Q8_0 requiere 16 GB o mas. No se especifican modelos de GPU concretos (RTX 4090, etc.).
- Opciones de despliegue: Ollama (`ollama run hf.co/tekneenes/CyberSec-Bilge-9B-v1-GGUF:Q4_K_M`), llama.cpp, LM Studio. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia es la etiqueta `qwen3`, que sugiere comparacion con la familia Qwen3 de ~9B, pero no hay cifras para contrastar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CyberSec-Bilge-9B-v1-GGUF | ~9B | no disponible | bilge-community-1.0 | Hugging Face (GGUF) |
| Modelos Qwen3 comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al ser un modelo orientado a ciberseguridad, conviene verificar cualquier dato tecnico (CVE, comandos, referencias MITRE) antes de usarlo en produccion.
- Limitaciones de contexto e idioma: solo se declaran turco e ingles; la longitud de contexto no esta publicada.
- Restricciones de licencia: la licencia bilge-community-1.0 es una licencia "other" con enlace a bilge.gov.tr/license; no se detallan en la informacion disponible las condiciones exactas para uso comercial, por lo que debe revisarse el texto completo antes de adoptarlo.
- Caveat de inferencia: el autor advierte explicitamente de no usar `repeat_penalty` de 1.1 o superior; valores mas altos pueden degradar la calidad.
- El modelo es una cuantizacion del base CyberSec-Bilge-9B-v1; el Q4_K_M introduce perdida de precision respecto al original, y el Q8_0 es casi sin perdida pero requiere mas memoria.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-GGUF
- Modelo base: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Licencia: https://bilge.gov.tr/license
