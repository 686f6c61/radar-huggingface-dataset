# Xylolabs/Phi-4-reasoning-MLX-4bit

## Resumen

Phi-4-reasoning-MLX-4bit es una cuantizacion en 4 bits del modelo de razonamiento Phi-4-reasoning de Microsoft, realizada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer de la familia Phi-4 orientado a tareas de razonamiento, entrenado para generar cadenas de pensamiento antes de la respuesta final, y esta disponible bajo licencia MIT.

La relevancia de esta variante radica en que reduce el modelo a un repositorio de 8,6 GB con una cuantizacion mixta de 4, 6 y 8 bits en grupos de 64 con normas, escalas y sesgos en BF16, lo que permite ejecutarlo en ordenadores con 16 GB de memoria unificada (con contexto de 8K) y aprovechar ventanas de hasta 32K a partir de 24 GB. Segun la model card, la cuantizacion mantiene una divergencia KL media de 0,01671 y un 93,70 % de coincidencia top-1 con la referencia BF16 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4, codigo de arquitectura `phi3` segun tags) |
| Parametros totales | no disponible (recuento de parametros sin verificar, no se debe inferir del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32K en hardware Apple Silicon con 24 GB o mas; 8K con 16 GB |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta con afinado por grupos de 64 y normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `microsoft/Phi-4-reasoning` (`1de18ec9`), un transformer autoregresivo de la familia Phi-4. La model card de la variante no documenta datos de entrenamiento del modelo original ni detalla procesos de RLHF o DPO. La cuantizacion emplea precision mixta entre capas (4, 6 y 8 bits) con cuantizacion afin a grupos de 64 parametros y metadatos en BF16.

Como innovacion tecnica de esta ficha, la model card reporta metricas de fidelidad frente al modelo BF16 en WikiText-2 y en prosa reservada, lo que permite cuantificar el coste de la cuantizacion: KL media de 0,01671 y 93,70 % de coincidencia top-1 en WikiText-2, y KL media de 0,00973 y 95,21 % de coincidencia top-1 en prosa reservada. El autor distribuye tambien una variante en 8 bits (15,58 GB) para escenarios donde se requiera mayor fidelidad.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento, orientado a la generacion de cadenas de pensamiento antes de la respuesta.
- Razonamiento de multiples pasos y resolucion de problemas, segun la orientacion del modelo base Phi-4-reasoning.
- Generacion de codigo y matematicas, capacidades que hereda del modelo base.
- Uso local en Apple Silicon con despliegue mediante `mlx-lm` y comandos de generacion directos.
- Capacidades multilingues y soporte concreto de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Ejecucion local de razonamiento en portatiles Apple: el modelo puede utilizarse con `mlx-lm` en MacBook Air o Mac mini de 16 GB para tareas de razonamiento y generacion de texto con contexto de hasta 8K, gracias a la cuantizacion de 8,6 GB.
- Asistentes conversacionales en escritorio: con 24 GB de memoria unificada se puede explotar una ventana de 32K para conversaciones multi-turno con historial extenso sin salir del dispositivo.
- Revision de codigo y explicacion de errores: el modelo base esta orientado a razonamiento y codigo, y la variante cuantizada permite uso local para explicar y depurar fragmentos en entornos sin GPU dedicada.
- Prototipado de agentes de razonamiento: la distribucion en MLX se puede integrar en flujos locales de prueba para validar prompts de razonamiento y decisiones de producto antes de desplegar el modelo original o la variante de 8 bits.
- Experimentacion academicada con cuantizacion: los datos de KL y coincidencia top-1 publicados permiten comparar el impacto de precisiones mixtas en tareas de razonamiento.
- Generacion de contenidos en local con privacidad: al ejecutarse en memoria unificada sin servicios externos, resulta adecuado para textos internos que no deben salir del dispositivo.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval u otras pruebas de tareas; solo reporta fidelidad de cuantizacion frente al modelo BF16 de referencia.

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 8,57 GB | 15,58 GB |
| WikiText-2 KL | 0,01671 | 0,00052 |
| WikiText-2 top-1 | 93,70 % | 98,29 % |
| Prosa reservada KL | 0,00973 | 0,00041 |
| Prosa reservada top-1 | 95,21 % | 98,58 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada de 16 GB o mas: ejecucion de la variante de 4 bits con contexto de hasta 8K.
- 24 GB o mas de memoria unificada: permite contexto de hasta 32K.
- 36, 48, 64, 128 y 256 GB de memoria unificada: tambien soportado con contexto de 32K, segun la tabla del autor.
- Requiere Apple Silicon; no es una variante para GPUs CUDA.
- Despliegue con `mlx-lm` (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-MLX-4bit --prompt "Hello"`).
- VRAM/throughput y latencias estimadas: no disponible. El tamano del repositorio es de 8,6 GB.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Formato |
|---|---:|---:|---|---|
| Xylolabs/Phi-4-reasoning-MLX-4bit | 8,57 GB | hasta 32K (segun memoria) | MIT | MLX safetensors |
| Xylolabs/Phi-4-reasoning-MLX-8bit | 15,58 GB | no disponible | MIT | MLX safetensors |
| microsoft/Phi-4-reasoning (base) | no disponible | no disponible | no disponible | safetensors (BF16) |

La comparativa de rendimiento frente a otros modelos de la misma categoria: no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: 93,70 % de coincidencia top-1 en WikiText-2 frente al BF16, inferior a la variante de 8 bits (98,29 %).
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; al estar orientado a razonamiento, conviene validar las cadenas de pensamiento en tareas criticas.
- Contexto limitado a 8K en equipos de 16 GB y a 32K en el resto; no se documenta la longitud maxima nativa del modelo base.
- Idiomas soportados no disponibles; conviene validar el rendimiento en castellano antes de uso en produccion.
- Restriccion de plataforma: requiere Apple Silicon y MLX; no es portable directamente a CUDA.
- El recuento de parametros sin verificar no debe usarse para inferir tamano de pesos ni requisitos de memoria.
- Licencia MIT, sin restricciones comerciales documentadas en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Variante 8 bits: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Guia del model zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
