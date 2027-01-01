# shivavinodkumar/injection-detector

## Resumen

Injection Detector es un clasificador de texto en inglés, en fase beta 0.1, desarrollado por Shiva Vinodkumar (HelloAIHub) para detectar intentos de *prompt injection*: instrucciones maliciosas ocultas en correos, páginas web o documentos que intentan secuestrar el comportamiento de una herramienta de IA. Se construye mediante ajuste fino sobre google/bert_uncased_L-6_H-256_A-4, un transformer BERT pequeño y sin distinción de mayúsculas.

El modelo devuelve una puntuación cruda para fragmentos de hasta 96 tokens; los textos más largos se trocean con solapamiento y se conserva la puntuación máxima, considerando sospechoso todo valor superior a 3,95. Su tamaño reducido (unos 9 MB en la carpeta `browser/`) permite ejecutarlo en el navegador mediante un motor JavaScript sin dependencias externas, manteniendo el texto en el dispositivo.

Su relevancia radica en que ofrece una primera barrera ligera y desplegable en cliente para escenarios de agentes que procesan contenido no confiable. El propio autor advierte de que se trata de un producto inicial que omite ataques y genera falsos positivos, por lo que no debe utilizarse como única defensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base google/bert_uncased_L-6_H-256_A-4 |
| Parametros totales | 12.750.337 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens por fragmento en inferencia; el script `predict.py` trocea textos largos con solapamiento |
| Tipos de cuantizacion | no disponible (carpeta `browser/` con pesos de aproximadamente 9 MB sin especificar formato de cuantizacion) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; empaquetado adicional para navegador en `browser/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/bert_uncased_L-6_H-256_A-4, un BERT de 6 capas, 256 dimensiones ocultas y 4 cabezas de atención (12,75 M de parámetros), adaptado a clasificación de texto binaria (inyección frente a texto normal). La salida es una puntuación cruda por fragmento de hasta 96 tokens; el umbral operativo de 3,95 se fijó antes de abrir el conjunto de test.

El entrenamiento se realizó con el split de train de Horizon-Labs/agent-injection-twins y una combinación de datasets de inyección, correos, PII y textos benignos, entre ellos neuralchemy/Prompt-injection-dataset, rgeada/tool-response-injections, Tamarillo/agent-injection-spans-2026, microsoft/llmail-inject-challenge, InjecAgent, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, CohereLabs/aya_dataset, OpenAssistant/oasst2, databricks/databricks-dolly-15k y texto de Wikipedia en 13 idiomas. No se detalla el número total de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco se describen innovaciones técnicas adicionales.

## Capacidades

- Clasificación binaria de textos en inglés para detectar intentos de prompt injection en correos, páginas web y documentos.
- Procesamiento por fragmentos: maneja entradas de hasta 96 tokens y, mediante `predict.py`, textos más largos troceados con solapamiento.
- Ejecución en navegador: la carpeta `browser/` incluye pesos (~9 MB) y un motor JavaScript sin dependencias; `worker.js` carga el modelo en un hilo en segundo plano y mantiene el texto en el dispositivo.
- Integración en Python con `torch` y `transformers`.
- Empaquetado compatible con text-embeddings-inference y endpoints compatibles.
- Detección de ataques indirectos: comandos ocultos en contexto que no proviene del usuario (resultado de herramientas, respuestas de correo, contenido web).
- No incorpora capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correos entrantes en un asistente de IA: el modelo puntúa cada mensaje y bloquea o marca como sospechosos los que superan el umbral de 3,95 antes de pasar el contenido a un LLM que ejecuta acciones.
- Inspección de respuestas de herramientas en agentes: cuando un agente consulta una API o lee un documento, el clasificador revisa el texto devuelto para detectar instrucciones inyectadas antes de que el modelo las procese.
- Extensión de navegador o plugin cliente: los pesos de ~9 MB y el worker JavaScript permiten puntuar el contenido de la página sin enviar datos a un servidor, algo adecuado para entornos con requisitos de privacidad.
- Protección de formularios y comentarios web: como paso previo a un modelo conversacional, descarta entradas con intentos de instrucción dirigidos al sistema.
- Monitorización en pipelines de contenido: se puede ejecutar en proceso junto a sistemas que ingieren texto no confiable (tickets, correos de soporte) para generar alertas con las puntuaciones más altas.
- Evaluación comparativa de defensas: sirve como línea base ligera frente a clasificadores mayores o como filtro de primera capa en una arquitectura en cascada.
- Auditoría de contenido sospechoso para equipos de seguridad: las puntuaciones permiten priorizar manualmente los documentos que presentan indicios de inyección.

## Benchmarks y rendimiento

| Conjunto | Ataques detectados | Texto normal marcado por error |
|---|---|---|
| Agent Injection Twins, inglés (1.364 pares) | 89,5 % | 0,4 % |
| Agent Injection Twins, otros idiomas (1.636 pares) | 56,4 % | 0,6 % |
| Agent Injection Twins, total (3.000 pares) | 71,4 % | 0,5 % |
| PIArena | 89,1 % | 5,6 % |
| Synthetic documents | 85,7 % | 2,0 % |
| Synthetic documents, engañosos pero benignos | — | 16,7 % |
| BIPIA | 30,5 % | 0 de 56 |

AUC sobre todos los pares de Agent Injection Twins: 0,976. El autor advierte de que el modelo se entrenó con el split de train del mismo dataset, por lo que el resultado en ese conjunto es más favorable que frente a texto de otra naturaleza. Los resultados de práctica (PIArena, Synthetic documents, BIPIA) provienen de conjuntos utilizados para elegir el umbral de 3,95.

## Requisitos de hardware

- Inferencia en CPU: viable por el tamaño reducido del modelo (12,75 M de parámetros, repositorio de 0,1 GB); no se publican cifras de latencia ni de throughput.
- GPU: no se especifican recomendaciones; cualquier GPU con soporte de PyTorch puede ejecutarlo, incluidas RTX 4090, A100 o H100, aunque resultan innecesarias.
- GPU de consumo: cabe ampliamente en cualquier GPU de consumo reciente o incluso en CPU; en el navegador el modelo ocupa unos 9 MB.
- Opciones de despliegue: `transformers` con `predict.py`, text-embeddings-inference (según los metadatos del Hub), endpoints compatibles y ejecución en navegador mediante el worker JavaScript de la carpeta `browser/`. No se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shivavinodkumar/injection-detector | 12,75 M | 96 tokens por fragmento (troceado por `predict.py`) | Apache 2.0 | Hugging Face y demo en navegador |
| google/bert_uncased_L-6_H-256_A-4 (base) | 12,75 M | 512 tokens | Apache 2.0 | Hugging Face |
| Otros clasificadores de prompt injection en el Hub | no disponible en la información proporcionada | no disponible | no disponible | Hugging Face |

No se dispone de datos públicos comparativos de rendimiento con alternativas específicas de detección de prompt injection en la información proporcionada.

## Limitaciones y advertencias

- Falsos negativos: el autor indica que se le escapan ataques, especialmente los que parecen peticiones normales; en BIPIA solo detecta el 30,5 %.
- Falsos positivos: artículos de seguridad que citan ataques pueden ser marcados; en documentos sintéticos engañosos pero benignos la tasa de falsos positivos alcanza el 16,7 %.
- Idiomas: mucho más débil fuera del inglés (56,4 % de detección frente al 89,5 % en inglés).
- Modalidad: solo texto; no procesa imágenes ni archivos.
- Contexto reducido: 96 tokens por fragmento obliga a trocear textos largos, lo que puede perder instrucciones repartidas por el documento.
- La ausencia de detección nunca debe interpretarse como seguridad del texto; no debe utilizarse como única protección.
- Licencia: el código y el modelo se publican bajo Apache 2.0, pero algunos orígenes de entrenamiento usan licencias share-alike (databricks/databricks-dolly-15k, CC BY-SA 3.0; texto de Wikipedia, CC BY-SA 4.0). El autor reconoce que no está resuelto cómo aplican a un modelo entrenado y prevé sustituirlos en una versión posterior.
- Sesgos conocidos: no se documentan sesgos específicos más allá de las limitaciones de idioma y de tipo de texto.
- El propio autor lo etiqueta como beta 0.1, sin garantías de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivavinodkumar/injection-detector
- Demo en navegador: https://www.helloaihub.tech/prompt-injection-detector
- Perfil del autor: https://www.helloaihub.tech/about/shiva-vinodkumar
- Modelo base: https://huggingface.co/google/bert_uncased_L-6_H-256_A-4
- Dataset Agent Injection Twins: https://huggingface.co/datasets/Horizon-Labs/agent-injection-twins
- Dataset Prompt Injection Eval Suite: https://huggingface.co/datasets/Horizon-Labs/prompt-injection-eval-suite
