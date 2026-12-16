# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parametros (2.031.739.904 parametros reales segun los metadatos del Hub) publicado por el usuario reaperdoesntknow, vinculado a Convergent Intelligence LLC: Research Division. Se trata de un ajuste fino por supervisión (SFT) realizado con TRL sobre el modelo DiStil-Qwen3-1.7B-uncensored, que a su vez forma parte de una cadena de destilación de conocimiento desde Qwen3-30B-A3B hacia variantes de 1.7B y 0.6B.

El modelo se presenta como el nodo "refinado con DISC" (Discrepancy Calculus) de la cadena DistilQwen, una metodologia propietaria del autor que aplica un marco de calculo de discrepancias al espacio de pesos. La model card incluye formulacion matematica y referencias a articulos con DOI, aunque no aporta detalles verificables sobre el dataset de entrenamiento, el numero de tokens vistos ni los hiperparametros usados.

Su relevancia practica es limitada pero concreta: es un modelo pequeno (1.7B) orientado a despliegue en el borde (edge) y entornos con recursos restringidos, con pipeline de text-generation y compatibilidad con transformers y text-generation-inference. La licencia no esta declarada de forma explicita, lo que constituye un riesgo relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3); detalles internos no disponibles |
| Parametros totales | 2.031.739.904 (~2,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 4,1 GB, compatible con BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card declara un campo `licence: license` sin especificar) |
| Formato de pesos | safetensors |
| Modelo base | reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored |
| Libreria | transformers |
| Framework de entrenamiento | TRL 0.29.1, Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0, Tokenizers 0.22.2 |
| Pipeline | text-generation |
| Descargas / likes | 1.932 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-03-28 / 2026-12-15 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3 en su variante de 1.7B, un transformer denso. El modelo no introduce cambios estructurales declarados: es un ajuste fino sobre DiStil-Qwen3-1.7B-uncensored, que a su vez procede de una destilacion de conocimiento desde Qwen3-30B-A3B (un modelo MoE de 30B con ~3B activos) hacia un estudiante de 1.7B. La model card menciona tres variantes de profesor (Instruct, Thinking, Coder) dentro de la coleccion DistilQwen, pero no especifica cual o cuales se usaron para este nodo concreto.

El entrenamiento se realizo mediante SFT con TRL, segun la model card. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o preferencias. La innovacion declarada es el "refinamiento DISC" (Discrepancy Calculus), un marco de teoria de la medida que cuantifica el desajuste entre integracion y diferenciacion mediante un operador de discrepancia y una descomposicion tipo "Mesh Fundamental Identity" (parte absolutamente continua, saltos y parte de Cantor) aplicada al espacio de pesos. La card cita un teorema de meta-discrepancia que afirma que la optimizacion clasica suave no puede capturar toda la estructura cuando la medida de hueco y la energia de discrepancia son positivas. Esta justificacion teorica no viene acompanada de ablaciones ni comparativas publicadas en la informacion disponible, por lo que debe tratarse como una afirmacion del autor no verificada.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (el ejemplo de la model card usa el formato de mensajes con rol `user`).
- Razonamiento y respuesta a preguntas generales, segun el ejemplo de "quick start" incluido en la card.
- Ajuste fino con SFT sobre un modelo base etiquetado como "uncensored", lo que sugiere un comportamiento menos restrictivo en rechazos, aunque no se documenta el alcance real.
- Compatibilidad con `transformers` (pipeline `text-generation`) y con text-generation-inference / endpoints compatibles.
- Destilacion desde un profesor Qwen3-30B-A3B: se espera capacidad de seguir instrucciones y formato de chat de Qwen3, sin datos cuantitativos que lo confirmen.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision, audio ni agentes multi-paso.
- Capacidades multilingues: no disponibles. No se declara lista de idiomas.

## Casos de uso

- Prototipado rapido en local: con 2,03B de parametros y pesos safetensors de ~4,1 GB, el modelo cabe en una GPU de consumo de 8-12 GB en BF16 o en cuantizacion de 4 bits, lo que permite iterar en cuadernos y scripts sin infraestructura dedicada.
- Despliegue en el borde (edge): la etiqueta `edge` de la card y el tamano reducido lo hacen adecuado para dispositivos con memoria limitada, siempre que se cuantice y se acepte un contexto corto no especificado.
- Generacion de texto conversacional en entornos de bajo coste: el pipeline `text-generation` con formato de mensajes permite montar un chatbot basico con `max_new_tokens` acotado, como en el ejemplo oficial.
- Destilacion y experimentacion academica: util como estudiante de referencia para reproducir o comparar cadenas de destilacion desde profesores MoE de 30B hacia modelos de 1.7B, especialmente por la documentacion de framework (TRL 0.29.1, Transformers 5.0.0).
- Evaluacion de la metodologia DISC: sirve como caso de estudio para investigadores interesados en el marco de Discrepancy Calculus descrito en el articulo con DOI 10.57967/hf/8194, aunque sin benchmarks publicados la validacion empirica queda pendiente.
- Base para ajustes finos posteriores: al ser un SFT sobre un modelo "uncensored", puede emplearse como punto de partida para tareas de dominio especifico donde se quiera evitar rechazos excesivos, asumiendo los riesgos de seguridad y licencia.
- Integracion en endpoints compatibles con TGI: la etiqueta `endpoints_compatible` sugiere despliegue en infraestructura gestionada tipo Hugging Face Inference Endpoints, util para pruebas de carga y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, y la busqueda web solo devuelve una referencia generica a una API de despliegue sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~4,1 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 6-8 GB para contexto moderado.
- VRAM estimada en cuantizacion de 4 bits (si se genera con herramientas externas, ya que el repo no publica GGUF): ~1,2-1,5 GB de pesos, con margen para 4-6 GB totales.
- GPU recomendadas: cualquier GPU con 8 GB o mas en BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); para servidores, A100, H100 o L40S, aunque el modelo es demasiado pequeno para aprovecharlas plenamente.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en BF16 y en tarjetas de 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), text-generation-inference (TGI) por la etiqueta `endpoints_compatible`; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible, aunque vLLM soporta arquitecturas Qwen3 y podria funcionar si la configuracion es compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Disctil-Qwen3-1.7B | ~2,03B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (1.932 descargas) |
| Qwen3-1.7B (oficial) | ~1,7B | 32.768 tokens (segun documentacion publica de Qwen3) | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face y ecosistema amplio |
| DiStil-Qwen3-1.7B-uncensored (modelo base) | ~2,03B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (1.602 descargas) |
| Qwen3-1.7B-Coder-Distilled-SFT | ~2,03B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (1.677 descargas) |

La comparativa con Qwen3-1.7B oficial es la mas informativa: el modelo oficial tiene licencia Apache 2.0 y contexto documentado, mientras que Disctil-Qwen3-1.7B no declara ni licencia ni contexto ni resultados. Frente al modelo base uncensored, la diferencia declarada es el refinamiento DISC, sin evidencia cuantitativa en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de un modelo etiquetado como "uncensored", es probable que presente menos rechazos ante contenido sensible, con el riesgo asociado en produccion.
- Riesgo de alucinacion: no evaluado. Un modelo de 1.7B destilado tiende a alucinar mas que modelos mayores, y no hay benchmarks que lo cuantifiquen.
- Limitaciones de contexto e idioma: la longitud de contexto no esta declarada y los idiomas soportados tampoco. No se debe asumir el contexto de 32K de Qwen3 oficial sin verificar la configuracion del repositorio.
- Restricciones de licencia: la licencia no esta disponible de forma explicita (la card declara `licence: license`, un valor generico). No hay autorizacion clara para uso comercial; conviene contactar con el autor antes de desplegar en produccion.
- Afirmaciones teoricas no verificadas: el marco Discrepancy Calculus y el teorema de meta-discrepancia se presentan sin ablaciones ni comparativas; la model card no documenta dataset, tokens ni hiperparametros, lo que dificulta la reproducibilidad.
- Trazabilidad del autor: el modelo proviene de una cuenta con un solo like y descargas moderadas, y la coleccion incluye varios modelos con nomenclatura similar; conviene verificar el hash y la configuracion antes de confiar en la procedencia.
- Despliegue: al no publicarse versiones GGUF ni cuantizaciones oficiales, el uso en CPU o en dispositivos de borde requiere cuantizar manualmente, con el riesgo de perdida de calidad no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Articulo "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Articulo "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI 10.57967/hf/8184)
- Articulo "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI 10.57967/hf/8194)
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo relacionado destacado: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
