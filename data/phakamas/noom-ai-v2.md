# Phakamas/noom-ai-v2

## Resumen

noom-ai-v2 es un ajuste fino del modelo Qwen2.5-1.5B-Instruct orientado a la generacion de contenido para Facebook en tailandes. Lo desarrolla el usuario Phakamas y esta especializado en el estilo de la pagina "หนุ่มนักออม" (un perfil de tematica financiera y de ahorro). El modelo parte de una base densa de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) con arquitectura transformer decoder-only, heredada integramente de Qwen2.5.

El ajuste se realizo mediante QLoRA con rango 16 sobre una GPU T4 de Google Colab, empleando un conjunto de datos muy reducido de 58 ejemplos de publicaciones tailandesas de alto engagement. La propuesta es, por tanto, un modelo de nicho: no busca competir en capacidades generales, sino replicar una formula de contenido concreta (posts ultracortos, mencion de cantidades de dinero, llamada a la accion y gancho personal) que, segun el autor, correlaciona con mayor interaccion.

Es relevante ahora como ejemplo de ajuste fino ligero y de bajo coste sobre un modelo pequeno, distribuido en formato GGUF cuantizado Q8_0 para su uso directo en Ollama. Su ventana de contexto y su licencia Apache 2.0 lo hacen facil de desplegar, aunque su utilidad queda acotada al idioma tailandes y a un dominio muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens; el ajuste uso secuencias de 2048) |
| Tipos de cuantizacion | Q8_0 (GGUF, 1,65 GB); el ajuste se entreno en QLoRA |
| Idiomas soportados | Tailandes (principal) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (noom-ai-v2.gguf); repo de 1,6 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, sin modificaciones estructurales. El ajuste fino se aplico con QLoRA de rango 16, tamano de lote 2 con acumulacion de gradiente de 4, 60 pasos maximos, tasa de aprendizaje 2e-4 y longitud de secuencia de 2048, ejecutado en una unica GPU T4 de Google Colab.

El conjunto de entrenamiento consta de solo 58 ejemplos de publicaciones tailandesas de Facebook con alto engagement, seleccionadas segun una formula de contenido basada en datos: posts de 15 palabras o menos (200,6 de engagement medio), inclusion de cantidades de dinero (multiplicador de 2,38), llamada a la accion con palabra clave (1,7) y gancho personal iniciado con "ผม" (1,3). El estilo objetivo empieza por "ผม" y termina en "ครับ", sin emojis ni hashtags. No se documenta el uso de RLHF ni DPO; el proceso es un ajuste supervisado sobre la base instruct.

## Capacidades

- Generacion de texto conversacional en tailandes, orientada a publicaciones de Facebook.
- Replica de un estilo concreto: posts ultracortos, gancho personal, cierre formal y mencion de cifras monetarias.
- Generacion de llamadas a la accion con palabras clave.
- Capacidades heredadas de Qwen2.5-1.5B-Instruct en razonamiento basico, codigo y matematicas, aunque no se validan ni se documentan tras el ajuste.
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada (la base lo soporta, pero el ajuste no lo menciona).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas en la practica al tailandes; el resto de idiomas no se evalua.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de publicaciones para paginas de finanzas personales en tailandes: el modelo produce textos con el formato exacto (gancho "ผม", cierre "ครับ", cifras de ahorro) que el autor asocio a mayor engagement.
- Creacion de variantes de copy para pruebas A/B: permite generar multiples versiones cortas de un mismo mensaje respetando la formula de contenido.
- Automatizacion de calendarios editoriales en redes sociales: integrado en un pipeline que genere borradores diarios para revision humana.
- Prototipado rapido de asistentes de contenido de nicho: su tamano (1,5B) y su formato GGUF permiten desplegarlo en local para iterar sin coste de API.
- Experimentacion academica o docente sobre ajuste fino con QLoRA: sirve como caso reproducible de especializacion de un modelo pequeno con muy pocos ejemplos.
- Generacion de textos de ahorro y educacion financiera breve: adecuado para microcontenidos donde la concision es un requisito.
- Despliegue en entornos con recursos limitados: al caber en CPU o GPU de gama baja mediante Ollama, puede ejecutarse en portatiles o dispositivos edge para tareas de generacion de texto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en cuantizacion Q8_0 (1,65 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: Ollama (soporte nativo mediante el Modelfile incluido), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| noom-ai-v2 | 1,5B | no disponible (base 32k) | Tailandes | Apache 2.0 | GGUF Q8_0 |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Multilingue (incluye tailandes) | Apache 2.0 | safetensors, GGUF |
| Typhoon 1.5 (SCB 10X) | 1,5B | 32.768 tokens | Tailandes, ingles | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Multilingue | Llama 3.2 Community | safetensors, GGUF |

El modelo base Qwen2.5-1.5B-Instruct es la referencia directa: noom-ai-v2 solo se diferencia por el ajuste de estilo. Frente a Typhoon 1.5, especializado en tailandes de forma general, noom-ai-v2 esta mas acotado a un unico formato de publicacion. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Entrenado con solo 58 ejemplos, lo que implica un riesgo alto de sobreajuste y de reproducir literalmente patrones del conjunto de entrenamiento.
- Riesgo elevado de alucinacion, especialmente en cifras financieras o afirmaciones factuales, dado el tamano del modelo y la escasez de datos.
- Capacidad multilingue practicamente nula fuera del tailandes; no debe usarse para castellano ni otros idiomas.
- Sesgo hacia un estilo y una tematica muy concretos (ahorro, finanzas personales, tono de la pagina "หนุ่มนักออม"); puede generar contenido inadecuado en otros contextos.
- El ajuste no documenta evaluaciones de seguridad ni filtros de contenido; en produccion requiere revision humana.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se especifica la longitud de contexto efectiva tras el ajuste; el entrenamiento uso secuencias de 2048, por lo que el rendimiento mas alla de esa longitud no esta validado.
- El repositorio incluye un conversor GGUF propio sin torch; conviene verificar su integridad antes de usarlo en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phakamas/noom-ai-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentacion de Ollama (importacion de GGUF): https://github.com/ollama/ollama
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
