# yusufpapurcu/papurcu-Bilge-9B-SystemOne

## Resumen

papurcu-Bilge-9B-SystemOne es un modelo de clasificación y toma de decisiones estructuradas derivado por ajuste fino del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario yusufpapurcu. A diferencia de un modelo generativo convencional, está orientado a producir decisiones tipadas (typed decisions) con probabilidades calibradas, un formato que el autor denomina CLEF y que resulta compatible con JEV (presumiblemente un esquema de evaluación o verificación estructurada). Con 9.031.693.312 parámetros, se distribuye en formato safetensors y se integra en el ecosistema transformers.

El modelo nace del interés por separar el razonamiento de la decisión final en sistemas de agentes y enrutamiento (agent-routing). En lugar de generar texto libre, SystemOne emite etiquetas de decisión con distribuciones de probabilidad calibradas, lo que facilita su uso como componente determinista dentro de pipelines de clasificación, enrutamiento de consultas o verificación de salidas. Es bilingüe turco-inglés, lo que refleja el origen del modelo base (BILGEM, instituto turco) y amplía su utilidad en entornos multilingües limitados a esos dos idiomas.

Su relevancia actual radica en la creciente demanda de modelos que actúen como "jueces" o enrutadores dentro de arquitecturas multiagente, donde se necesita una salida estructurada y calibrada más que una respuesta en lenguaje natural. La licencia bilge-community-1.0 y el acceso restringido (gated) condicionan su adopción, pero su tamaño de 9B lo sitúa en un rango manejable para despliegues con GPUs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, según tags; base BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3 (según los tags de Hugging Face) y parte del checkpoint BILGEM-AI/Bilge-9B-base, sobre el que se aplica un ajuste fino orientado a la producción de decisiones tipadas. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación declarada es el formato CLEF de decisiones estructuradas con probabilidades calibradas, pensado para que la salida sea verificable y compatible con JEV, lo que sugiere un entrenamiento supervisado sobre pares de entrada-decisión más que un ajuste generativo clásico.

No se especifican detalles sobre atención lineal, decodificación especulativa ni otras optimizaciones de inferencia. El pipeline declarado es text-classification, coherente con el enfoque de emitir etiquetas en lugar de texto libre. El tamaño del repositorio (18,6 GB) es consistente con pesos en precisión de 16 bits para 9B parámetros.

## Capacidades

- Clasificación de texto y emisión de decisiones tipadas con probabilidades calibradas.
- Enrutamiento de agentes (agent-routing): selección de la acción o herramienta adecuada dentro de un flujo multiagente.
- Salida estructurada compatible con CLEF y JEV, apta para verificación automática.
- Soporte bilingüe turco-inglés.
- Integración con transformers y con text-embeddings-inference.
- Compatibilidad con endpoints (endpoints_compatible).
- No se documentan capacidades de visión, audio, tool calling generativo ni modo thinking.

## Casos de uso

- Enrutamiento de consultas en sistemas multiagente: SystemOne recibe la consulta del usuario y emite una decisión tipada sobre qué agente o herramienta debe atenderla, con una probabilidad calibrada que permite aplicar umbrales de confianza antes de derivar.
- Clasificación de tickets de soporte: dado un mensaje entrante, el modelo asigna una categoría estructurada (facturación, técnico, reclamación) con probabilidad asociada, facilitando el triaje automático en mesas de ayuda.
- Verificación de salidas (guardrails): como juez que decide si una respuesta generada por otro modelo cumple un criterio, emitiendo una decisión binaria o multiclase calibrada.
- Moderación de contenido bilingüe turco-inglés: clasificación de textos según políticas predefinidas, aprovechando el soporte nativo de ambos idiomas.
- Automatización de flujos de decisión en back-office: selección de la siguiente acción en procesos administrativos (aprobar, revisar, rechazar) con probabilidades que alimentan reglas de negocio.
- Evaluación estructurada de candidatos o respuestas: uso como componente de scoring en pipelines de evaluación donde se requiere una etiqueta consistente y reproducible en lugar de texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- En cuantización de 8 bits: en torno a 9-10 GB de pesos, viable en GPUs de 16-24 GB.
- En cuantización de 4 bits: en torno a 5-6 GB de pesos, posible en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 para uso individual en fp16 o cuantizado.
- Opciones de despliegue: transformers, text-embeddings-inference (declarado en tags), y previsiblemente vLLM o TGI si se confirma compatibilidad; llama.cpp/Ollama no están declarados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| papurcu-Bilge-9B-SystemOne | 9,03B | no disponible | tr, en | bilge-community-1.0 (gated) | Clasificación y decisiones tipadas |
| BILGEM-AI/Bilge-9B-base | 9B (aprox.) | no disponible | tr, en | no disponible | Modelo base generativo |
| Qwen3-8B | 8B (aprox.) | no disponible | multilingüe | Apache 2.0 (según familia) | Generación y razonamiento |
| Llama 3.1 8B | 8B | 128K | multilingüe | Llama 3.1 Community | Generación general |

La comparativa con modelos generativos es orientativa: SystemOne no compite en generación de texto sino en clasificación estructurada, por lo que las métricas de MMLU o HumanEval no serían directamente aplicables.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia bilge-community-1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Solo soporta turco e inglés; no se garantiza rendimiento en otros idiomas.
- No se documentan sesgos conocidos, pero al derivar de un modelo base turco-inglés puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinación reducido por su enfoque de clasificación, pero las probabilidades calibradas deben validarse en el dominio de destino antes de confiar en umbrales fijos.
- Longitud de contexto no disponible: limita el diseño de entradas largas en producción.
- Sin datos de benchmarks: no es posible comparar su rendimiento con alternativas de forma objetiva.
- El formato CLEF/JEV requiere que el consumidor implemente el parser correspondiente; no es una salida de texto libre estándar.
- Creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes: ecosistema y soporte comunitario aún inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/yusufpapurcu/papurcu-Bilge-9B-SystemOne
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
