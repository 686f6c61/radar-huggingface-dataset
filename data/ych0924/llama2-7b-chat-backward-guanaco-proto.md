# YCH0924/llama2-7b-chat-backward-guanaco-proto

## Resumen

`YCH0924/llama2-7b-chat-backward-guanaco-proto` es un adaptador LoRA publicado por el usuario YCH0924 que se aplica sobre el modelo base `TinyLlama/TinyLlama-1.1B-Chat-v1.0`. A pesar del nombre, el modelo subyacente no es Llama 2 de 7B sino TinyLlama de 1.1B parametros, por lo que las expectativas de capacidad deben ajustarse a ese tamano. El repositorio ocupa 0.1 GB y contiene unicamente los pesos del adaptador en formato safetensors, gestionados con la libreria PEFT.

Se trata de un prototipo experimental: la model card fue generada automaticamente por el Trainer de Hugging Face y no documenta el dataset de entrenamiento, la composicion de los datos ni los resultados de evaluacion. El entrenamiento consta de solo 20 pasos con un batch total de 4, lo que sugiere un ajuste minimo y no convergido, orientado a validar el pipeline mas que a producir un modelo listo para produccion.

Su relevancia es limitada y de caracter educativo o de trazabilidad: sirve como ejemplo de como se publica un adaptador LoRA sobre TinyLlama con licencia Apache 2.0, pero no debe considerarse un modelo competitivo frente a alternativas consolidadas de su misma categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat-v1.0) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador se publica sobre un base de 1.1B parametros; el numero de parametros entrenables del LoRA no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base TinyLlama usa 2048 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; la cuantizacion depende del base y del runtime) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT 0.22.0) sobre TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.1B parametros. El adaptador se entrena con los pesos base congelados y solo actualiza las matrices de bajo rango inyectadas en las capas de atencion y proyeccion, lo que explica que el repositorio ocupe 0.1 GB frente a los aproximadamente 2.2 GB del modelo base en fp16.

Los hiperparametros documentados son: learning rate 2e-4, train batch size 2, eval batch size 8, gradient accumulation steps 2 (batch total efectivo 4), seed 42, optimizador PagedAdamW de 8 bits con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con 1 paso de warmup, 20 pasos de entrenamiento totales y precision mixta nativa (AMP). No se especifica el dataset, el numero de tokens vistos, ni si hubo RLHF, DPO o SFT supervisado. Con 20 pasos y batch efectivo 4, el adaptador ha visto como maximo unos 80 ejemplos, lo que es insuficiente para un ajuste de instrucciones significativo. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional, heredada del base TinyLlama-1.1B-Chat-v1.0.
- Razonamiento basico y respuesta a instrucciones simples, limitado por el tamano de 1.1B y por el escaso entrenamiento del adaptador.
- Generacion de codigo y matematicas basicas, con fiabilidad baja esperable a este tamano.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de pipelines LoRA: el adaptador sirve para verificar el flujo completo de carga con PEFT, aplicacion sobre TinyLlama y generacion de texto en un entorno de desarrollo, antes de invertir en un entrenamiento real.
- Experimentos academicos de ajuste eficiente: util como referencia para comparar hiperparametros (learning rate, scheduler, optimizador de 8 bits) en un base pequeno de 1.1B sin necesidad de GPUs de gran memoria.
- Pruebas de integracion con Transformers y PEFT: permite validar versiones concretas de la libreria (PEFT 0.22.0, Transformers 5.27.0) en un entorno controlado con un checkpoint pequeno de 0.1 GB.
- Demostraciones educativas de fine-tuning: adecuado para explicar en un curso o tutorial como se publica un adaptador LoRA en Hugging Face con licencia Apache 2.0 y metadatos de base_model.
- Evaluacion de riesgos de nomenclatura: el nombre del repositorio menciona "llama2-7b" mientras el base es TinyLlama-1.1B, lo que lo convierte en un caso practico para auditar metadata y evitar confusiones en catalogos internos de modelos.
- Base para iteraciones posteriores: el adaptador puede servir como punto de partida para continuar el entrenamiento con un dataset documentado y un numero de pasos suficiente, reutilizando la configuracion de PEFT ya validada.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene una entrada con la lista de resultados vacia (`"results": []`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0.1 GB; el base TinyLlama-1.1B en fp16 requiere aproximadamente 2.2 GB de pesos mas overhead de activaciones y KV cache, por lo que la inferencia cabe en torno a 3-4 GB de VRAM en fp16 y menos de 1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de 4-6 GB y en CPU con llama.cpp.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con al menos 4 GB de VRAM en fp16 y en GPUs de 2-4 GB con cuantizacion.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador sobre el base), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama tras fusionar el adaptador con el base y exportar a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a 1.1B parametros se esperan decenas de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YCH0924/llama2-7b-chat-backward-guanaco-proto | 1.1B (base) + LoRA | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (52 descargas) |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1.1B | 2048 tokens | Benchmarks publicados por el autor del base | Apache 2.0 | Hugging Face |
| Llama 2 7B Chat | 7B | 4096 tokens | Benchmarks publicados por Meta | Llama 2 Community License | Hugging Face y distribucion oficial |
| Mistral 7B Instruct | 7B | 8192 tokens | Benchmarks publicados por Mistral AI | Apache 2.0 | Hugging Face |

Frente a TinyLlama-1.1B-Chat-v1.0, este adaptador no aporta mejoras documentadas y anade una capa de dependencia (PEFT) sin evaluacion. Frente a Llama 2 7B Chat o Mistral 7B Instruct, la diferencia de escala es de mas de seis veces en parametros, con contextos mayores y benchmarks publicados en ambos casos.

## Limitaciones y advertencias

- Entrenamiento minimo: 20 pasos con batch efectivo 4 implican unos 80 ejemplos vistos como maximo, lo que produce un ajuste practicamente nulo y riesgo alto de respuestas incoherentes o degeneradas.
- Nombre enganoso: el identificador menciona "llama2-7b" pero el base es TinyLlama-1.1B; cualquier evaluacion basada en el nombre dara expectativas erroneas.
- Dataset no documentado: se desconoce la composicion, el idioma y la procedencia de los datos de entrenamiento, lo que impide evaluar sesgos y calidad.
- Riesgo de alucinacion: elevado por el tamano reducido del base (1.1B) y la ausencia de evaluacion.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones tecnicas del base y no hay garantias de calidad.
- Uso en produccion: no recomendado; el checkpoint debe tratarse como prototipo experimental.
- Dependencias de version: entrenado con PEFT 0.22.0, Transformers 5.27.0 y PyTorch 2.14.1+cu130; versiones distintas pueden requerir ajustes de carga.

## Enlaces

- Hugging Face: https://huggingface.co/YCH0924/llama2-7b-chat-backward-guanaco-proto
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria Transformers: https://huggingface.co/docs/transformers
