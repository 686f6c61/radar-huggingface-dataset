# Zyrabit-Hub/zyra-support-Q5_K_M

## Resumen

Zyra Support & Customer Service Ambassador (Kai) es un modelo de generacion de texto especializado en atencion al cliente, desarrollado por Zyrabit-Hub. Se trata de un ajuste fino con LoRA sobre Qwen/Qwen2.5-3B-Instruct, una arquitectura transformer de 3.000 millones de parametros, y se distribuye cuantizado en formato GGUF Q5_K_M (aproximadamente 2,07 GiB) para inferencia local. Forma parte del pipeline "soberano" de Zyrabit Forge (Wrangler, Alchemist, Fusion, Cortex), orientado a despliegues de IA en local sin dependencia de la nube.

El modelo esta disenado para responder consultas de soporte y atencion al cliente en el contexto de la marca Zyrabit, con una evaluacion interna de 200 preguntas en 10 categorias que reporta una precision global del 61,5 % (123/200). La version 2.0.0 mejora 18 puntos porcentuales respecto a la version 1 (43,5 %), gracias a una mayor cobertura del dataset de soporte. Su licencia Apache 2.0 y su reducido tamano lo hacen apto para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con ajuste fino LoRA |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 8192 tokens (segun el ejemplo de despliegue con `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M (GGUF) |
| Idiomas soportados | No disponible (la evaluacion interna incluye una categoria "Bilingue" con 80 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q5_K_M, ~2,07 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA utilizando un dataset de soporte v2 (version 2.0.0 del modelo). El entrenamiento se realizo durante 6 epocas, frente a las 8 de la version 1, y la mejora de precision (de 43,5 % a 61,5 %) se atribuye a una mayor cobertura de datos en lugar de a un entrenamiento mas prolongado.

La cuantizacion Q5_K_M reduce los pesos a aproximadamente 2,07 GiB, lo que permite ejecucion en CPU o GPU de gama media. El modelo utiliza la plantilla de chat ChatML propia de Qwen2.5 y se distribuye con el hash SHA-256 `832fbd0979ea1747297fd952ff5eec7cbac4ba40c21d083c68d3d2441f57e37e`. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a conversaciones de atencion al cliente y soporte.
- Respuestas sobre productos de Zyrabit (95 % de precision en la categoria "Productos" de la evaluacion interna).
- Manejo de consultas de privacidad (85 %) y de pricing (70 %).
- Capacidad bilingue segun la evaluacion interna (80 % en la categoria "Bilingue"), aunque los idiomas concretos no estan especificados.
- Gestion de preguntas fuera de alcance con un 50 % de acierto.
- Soporte de tool calling y razonamiento multi-paso: debil (25 % en la evaluacion interna).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada en tienda online: el modelo responde consultas sobre catalogo, precios y politicas de privacidad con un 95 % y 70 % de precision respectivamente en la evaluacion interna, adecuado para un primer nivel de soporte en local.
- Chatbot de soporte en local para entornos con requisitos de soberania de datos: al ejecutarse como GGUF Q5_K_M (~2,07 GiB) con llama.cpp o llama-server, puede desplegarse en infraestructura propia sin enviar conversaciones a la nube.
- Clasificacion y respuesta a preguntas frecuentes: con 8192 tokens de contexto puede gestionar historiales de conversacion multi-turno y consultas con contexto extenso.
- Asistente interno de documentacion de producto: la alta precision en la categoria "Productos" (95 %) lo hace util para responder dudas sobre el catalogo de Zyrabit en herramientas internas.
- Filtro de consultas fuera de alcance: aunque con un 50 % de acierto, puede emplearse como primera capa para derivar consultas no relacionadas hacia un agente humano.
- Soporte bilingue basico: la categoria "Bilingue" alcanza un 80 %, por lo que puede atender consultas en dos idiomas en escenarios de bajo riesgo, siempre con supervision.
- Prototipado rapido de asistentes conversacionales: su tamano reducido y licencia Apache 2.0 permiten integrarlo en pruebas de concepto y pipelines de desarrollo sin coste de licencia.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre 200 preguntas en 10 categorias (version 2.0.0):

| Metrica | Resultado |
|---|---:|
| Precision global | 61,5 % (123/200) |
| Latencia media | 3,52 s / pregunta |
| Productos | 95 % |
| Privacidad | 85 % |
| Bilingue | 80 % |
| Pricing | 70 % |
| Competidores | 55 % |
| Escalado / PII | 55 % |
| Tecnico | 55 % |
| Fuera de alcance | 50 % |
| Identidad | 45 % |
| Herramientas / razonamiento | 25 % |

Comparativa con la version 1 del mismo modelo: 43,5 % (87/200) frente a 61,5 % (123/200) en la v2, una mejora de 18 puntos porcentuales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GiB para los pesos en Q5_K_M, mas el espacio de la cache KV para el contexto configurado (hasta 8192 tokens).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB de VRAM o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y tambien en CPU.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente; no requiere A100 ni H100.
- Opciones de despliegue: llama.cpp (`llama-server -m zyra-support-Q5_K_M.gguf -c 8192`), Ollama, y el motor nativo de Zyrabit Forge (`make cortex-install` y `scripts/cortex/chat.sh`).
- Latencia y throughput estimados: 3,52 s por pregunta segun la evaluacion interna del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zyra Support (Kai) Q5_K_M | 3B (base Qwen2.5-3B-Instruct) | 8192 tokens | 61,5 % en evaluacion interna propia | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Modelos de soporte ajustados de 3B (otros) | ~3B | No disponible | No disponible | Variable | No disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia claro es su modelo base, Qwen2.5-3B-Instruct, del que hereda arquitectura, tamano y licencia.

## Limitaciones y advertencias

- La identidad de marca empeoro respecto a la version 1 (45 % en la evaluacion interna); el autor indica que se reforzara en la v3.
- Tool calling y razonamiento multi-paso son debiles (25 %), por lo que no es recomendable para flujos agenticos complejos.
- Riesgo de alucinacion en datos de contacto: el modelo puede inventar correos electronicos y URLs, y no debe usarse como fuente oficial de contacto.
- Precision global moderada (61,5 %): requiere supervision humana o filtros adicionales en produccion.
- Las categorias "Competidores", "Escalado / PII", "Tecnico" y "Fuera de alcance" rondan el 50-55 %, insuficientes para automatizacion sin revision.
- Los idiomas soportados no estan detallados; la evaluacion bilingue (80 %) no especifica que par de idiomas cubre.
- No hay datos publicados de benchmarks estandar ni de sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta especializado en la marca Zyrabit y su comportamiento fuera de ese dominio no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Zyrabit-Hub/zyra-support-Q5_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
