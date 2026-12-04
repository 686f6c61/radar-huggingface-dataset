# warped-community/gemma-4-E2B-it-compact-litert-lm

## Resumen

Gemma 4 E2B IT Compact (LiteRT-LM) es una conversión del modelo Google Gemma 4 E2B IT empaquetada en formato LiteRT-LM para su ejecución en dispositivos. La publica el usuario `warped-community` como espejo del build `elcooooo/gemma-4-E2B-it-latn-arab-cyrl-1.75GB-litertlm`, del que se conservan los pesos QAT originales de Google. Está pensada para inferencia on-device en Android, en el contexto del proyecto Warped.

Se trata de una variante con vocabulario podado y orientada a texto, que preserva los pesos cuantizados con entrenamiento consciente de cuantización (QAT) del modelo base `google/gemma-4-E2B-it`. El repositorio ocupa 1,7 GB y se distribuye bajo la licencia Gemma. La información pública disponible es muy limitada: no se detallan idiomas, benchmarks ni parámetros exactos más allá de lo indicado en la model card.

Por su formato LiteRT-LM y su tamaño contenido, el interés principal es el despliegue local en dispositivos móviles sin conexión, manteniendo la fidelidad de los pesos originales de Google para los alfabetos latino, árabe y cirílico. No obstante, al ser un espejo de comunidad con pocas descargas, conviene tratarlo como artefacto experimental más que como distribución oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 E2B, transformer) |
| Parametros totales | no disponible (el nombre E2B sugiere la variante "effective 2B" de Gemma 4, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos QAT del modelo base; empaquetado LiteRT-LM de 1,7 GB |
| Idiomas soportados | alfabetos latino, arabe y cirilico (segun la model card); lista de idiomas no disponible |
| Licencia | gemma |
| Formato de pesos | LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna en la información proporcionada. El modelo deriva de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B con ajuste por instrucciones (IT). Esta conversión concreta no reentrena el modelo: la model card indica que preserva los pesos QAT exactos de Google, es decir, los pesos resultantes del entrenamiento consciente de cuantización del modelo base.

La novedad técnica del artefacto es el empaquetado en LiteRT-LM y la poda de vocabulario limitada a los alfabetos latino, árabe y cirílico, lo que reduce el tamaño del tokenizador y del modelo (1,7 GB) para su uso en dispositivos. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta conversión.

## Capacidades

- Generación de texto conversacional en modo instrucciones (IT), heredada del modelo base Gemma 4 E2B IT.
- Cobertura de escritura en alfabeto latino, árabe y cirílico, según la poda de vocabulario declarada.
- Inferencia on-device mediante LiteRT-LM, orientada a ejecución local en Android.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles; la model card describe el build como text-only.

## Casos de uso

- Asistentes de texto sin conexión en Android: el empaquetado LiteRT-LM permite ejecutar el modelo localmente en el dispositivo, útil en escenarios sin conectividad o con requisitos de privacidad.
- Traducción y escritura entre alfabetos latino, árabe y cirílico: la poda de vocabulario a estos tres sistemas de escritura está pensada para cubrir esas lenguas con un tokenizador más compacto.
- Procesamiento de texto en el borde (edge computing): al ocupar 1,7 GB, puede integrarse en aplicaciones móviles que necesiten generación de texto sin enviar datos a la nube.
- Prototipado de aplicaciones móviles con IA generativa: sirve como base para experimentar con LiteRT-LM en el ecosistema Warped/Android.
- Sustitución de llamadas a API en entornos con latencia o coste de red críticos, manteniendo el modelo en el dispositivo.
- Evaluación comparativa de builds comunitarios frente al modelo oficial de Google para medir el impacto de la poda de vocabulario y el empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,7 GB, por lo que se necesita al menos esa cantidad de memoria libre para cargar los pesos, más el overhead del runtime.
- GPU recomendadas: no disponible; el formato LiteRT-LM está orientado a aceleradores móviles (GPU/NPU de dispositivos Android) más que a GPU de escritorio.
- Cabe en dispositivos de consumo: sí, por tamaño, en móviles y tablets Android con memoria suficiente; no se especifican modelos concretos.
- Opciones de despliegue: runtime LiteRT-LM (Google AI Edge); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B IT Compact (este) | no disponible | no disponible | LiteRT-LM | gemma | espejo de comunidad, 9 descargas |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | safetensors (habitual) | gemma | oficial de Google |
| elcooooo/gemma-4-E2B-it-latn-arab-cyrl-1.75GB-litertlm | no disponible | no disponible | LiteRT-LM | gemma | build original del que deriva este espejo |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un espejo de comunidad con muy poca tracción (9 descargas, 0 likes); no es una distribución oficial de Google.
- La poda de vocabulario a latino, árabe y cirílico puede degradar el rendimiento en otros alfabetos o idiomas no cubiertos.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad para esta conversión.
- La licencia Gemma impone condiciones de uso, obligaciones de atribución y restricciones que deben revisarse antes de un uso comercial.
- El formato LiteRT-LM limita las opciones de despliegue a runtimes compatibles; no se indica soporte para servidores de inferencia convencionales.
- No se especifican la longitud de contexto ni los idiomas exactos, lo que dificulta planificar su uso en producción.
- Al conservar los pesos QAT del modelo base, cualquier limitación del Gemma 4 E2B IT original se hereda en esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/warped-community/gemma-4-E2B-it-compact-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build original del que es espejo: https://huggingface.co/elcooooo/gemma-4-E2B-it-latn-arab-cyrl-1.75GB-litertlm
- LiteRT-LM (Google AI Edge): no disponible en la informacion proporcionada.
