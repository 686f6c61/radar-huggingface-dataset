# soketlabs/EKA-1-GGUF

## Resumen

EKA-1-GGUF es la distribucion en formato GGUF del modelo soketlabs/EKA-1, un modelo de lenguaje de texto orientado a matematicas, codigo y razonamiento (MCR, Math-Code-Reasoning) desarrollado bajo el Proyecto EKA y financiado por la IndiaAI Mission. Esta version esta pensada para su uso con llama.cpp y ofrece los pesos del modelo base ya cuantizados en tres variantes (BF16, Q8_0 y Q5_K_M) con la plantilla de chat embebida en cada fichero.

El modelo base emplea una arquitectura hibrida que combina bloques Mamba-2, Latent Mixture-of-Experts y Multi-Latent Attention, con 26.300 millones de parametros totales y 3.600 millones activos por token, y una ventana de contexto de 64.000 tokens ampliable mediante YaRN. Esta combinacion busca un equilibrio entre eficiencia de inferencia (al activar solo una fraccion de los parametros) y calidad en tareas de razonamiento y codigo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamano en hardware mas modesto gracias a la cuantizacion, aunque con una salvedad tecnica importante: la arquitectura `eka` aun no esta soportada por llama.cpp upstream, por lo que es necesario aplicar un parche especifico sobre un commit concreto antes de compilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + Latent Mixture-of-Experts + Multi-Latent Attention |
| Parametros totales | 26.300 millones (segun model card); 25.272.149.184 segun safetensors |
| Parametros activos | 3.600 millones por token |
| Longitud de contexto | 64.000 tokens (por defecto, YaRN); ampliable a 128K+ con `--rope-scale` |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M (esta ultima con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

EKA-1 es un transformer hibrido que sustituye parte del stack de atencion clasico por bloques Mamba-2 (modelo de espacio de estados) combinados con Multi-Latent Attention y capas Latent Mixture-of-Experts. El resultado es un modelo de 26.300 millones de parametros totales en el que solo se activan 3.600 millones por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor.

La ventana de contexto por defecto es de 64.000 tokens, configurada mediante YaRN (`4096 * 16`), y puede extenderse a 128K o mas ajustando `--rope-scale` en llama.cpp. La model card remite al informe tecnico del modelo base para los detalles de datos de entrenamiento, composicion del dataset y posibles fases de alineacion (RLHF/DPO); esta informacion no se detalla en la ficha de la version GGUF.

## Capacidades

- Generacion de texto orientada a matematicas, programacion y razonamiento logico (perfil MCR).
- Razonamiento multi-paso, adecuado para problemas que requieren descomposicion y verificacion.
- Generacion y comprension de codigo en contextos de desarrollo.
- Conversacion multi-turno gracias a la plantilla de chat embebida y a la ventana de 64K tokens.
- Servicio mediante API compatible con OpenAI a traves de `llama-server`.
- Contexto extendido hasta 128K+ tokens con ajuste de RoPE scaling.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Idiomas soportados: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso y explicar el procedimiento, aprovechando su entrenamiento especifico en matematicas y su capacidad de razonamiento multi-paso.
- Generacion de codigo en local: con la cuantizacion Q5_K_M (20,3 GB) es viable desplegar un asistente de programacion en una estacion de trabajo con GPU consumer de gama alta, sin depender de la nube.
- Analisis de repositorios y documentos largos: la ventana de 64K tokens permite procesar ficheros de codigo extensos o documentacion tecnica completa en una sola pasada.
- Servicio de API interna: `llama-server` expone una API compatible con OpenAI, lo que facilita integrar el modelo en herramientas internas, pipelines de CI/CD o prototipos de agentes.
- Educacion y tutoria tecnica: el perfil MCR lo hace adecuado para explicar conceptos de matematicas y programacion con razonamiento detallado.
- Procesamiento por lotes en CPU/GPU mixto: al poder repartir capas entre GPU y CPU (sin `-ngl all`), encaja en entornos con VRAM limitada para tareas de generacion no interactivas.
- Investigacion sobre arquitecturas hibridas: util para estudiar el comportamiento de Mamba-2 + MoE en tareas de razonamiento frente a transformers densos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico del modelo base (https://soket.ai/reports/eka-1-technical-report.pdf) para los datos de evaluacion, pero no se incluyen cifras en la ficha de la version GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, solo pesos):
  - BF16: ~50,6 GB.
  - Q8_0: ~26,9 GB.
  - Q5_K_M: ~20,3 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB, L40S o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q5_K_M.
- Cabe en GPU consumer: si, con Q5_K_M en tarjetas de 24 GB; Q8_0 requiere 32 GB o mas o reparto parcial con CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con el parche `llama-cpp-eka.patch` aplicado sobre el commit `8e821c729`. No hay soporte upstream todavia, por lo que vLLM, TGI u Ollama no estan disponibles de forma directa.
- Reparto GPU/CPU: omitir `-ngl all` permite que llama.cpp coloque tantas capas como permita la memoria y ejecute el resto en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EKA-1 (GGUF) | 26,3B / 3,6B | 64K (ampliable a 128K+) | Apache 2.0 | GGUF en HF, requiere parche de llama.cpp |
| Modelos MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de ~7B-13B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La arquitectura `eka` no esta soportada por llama.cpp upstream: es obligatorio aplicar el parche sobre el commit `8e821c729`, lo que complica el despliegue y el mantenimiento.
- El modelo esta enfocado a matematicas, codigo y razonamiento; su rendimiento en otras tareas (redaccion creativa, dialogo general) no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en problemas matematicos o de codigo que requieran verificacion formal.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue fuera del ingles sin datos adicionales.
- La ventana de contexto extendida (128K+) requiere ajuste manual de `--rope-scale` y puede degradar la calidad si se configura incorrectamente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el informe tecnico y la model card del modelo base para condiciones adicionales.
- El tamano del repositorio (97,8 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- La fecha de creacion indicada (2026) debe tratarse con cautela; verificar la procedencia del modelo antes de usarlo en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/soketlabs/EKA-1-GGUF
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Informe tecnico: https://soket.ai/reports/eka-1-technical-report.pdf
- Parche de llama.cpp: https://huggingface.co/soketlabs/EKA-1-GGUF/blob/main/llama_cpp_patch/llama-cpp-eka.patch
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Formulario de feedback: https://docs.google.com/forms/d/e/1FAIpQLSfeNsJGX1kG6PrqPd7awkBhZD5NfuqUA3av7Fp4c6xIRvXeAw/viewform
