# SargeDev/Edge0-Cyber-Uncensored-nvfp4-v2

## Resumen

Edge0-Cyber-Uncensored-nvfp4-v2 es una variante derivada del modelo Edge0-145B-NVFP4 publicada por el usuario SargeDev. Se trata de un modelo de tipo Mixture of Experts (MoE) con arquitectura "latent-moe" y cuantizacion NVFP4 de 4 bits, orientado a inferencia en el borde (edge inference), agentes y generacion de codigo. El modelo base fue desarrollado por Edge0; esta version es una modificacion comunitaria no oficial.

La modificacion consiste en una "abliteracion" (abliteration) aplicada sobre los pesos: dos proyecciones a nivel de tensor que eliminan direcciones de rechazo (refusal directions), una general y otra especifica del dominio cibernetico. Segun la model card, el cambio afecta a 97 tensores del archivo `model-skeleton.gguf`, mientras que el pool de expertos NVFP4 (47,6 GB), la tabla de n-gramas (51,2 GB), las proyecciones latentes, el tokenizador y la cabeza de borrador MTP permanecen identicos al modelo base.

Es relevante ahora porque muestra un caso medido de abliteracion sobre un MoE cuantizado a 4 bits de gran tamano (el nombre comercial indica 145B, aunque los metadatos del Hub informan de 4.947.698.560 parametros en los pesos), con resultados de evaluacion publicados y comparados frente al modelo original y frente a su version v1. La model card advierte explicitamente que se trata de un derivado comunitario para investigacion y educacion, no de un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con proyecciones latentes ("latent-moe"); transformer no confirmado en detalle |
| Parametros totales | 4.947.698.560 segun metadatos del Hub; la model card denomina al modelo base "Edge0-145B" (dato en conflicto, no disponible el desglose oficial) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, NVIDIA); formato GGUF para el esqueleto de pesos |
| Idiomas soportados | no disponibles |
| Licencia | edge0-community-model-1.0 |
| Formato de pesos | GGUF (`model-skeleton.gguf`) mas pool de expertos NVFP4 y tabla de n-gramas en archivos separados |

## Arquitectura y entrenamiento

El modelo es un derivado de Edge0/Edge0-145B-NVFP4, un MoE cuantizado en NVFP4 (formato de punto flotante de 4 bits de NVIDIA). Segun la model card, la arquitectura incluye una tabla de n-gramas de 51,2 GB, proyecciones latentes y una cabeza de borrador MTP (multi-token prediction) usada para decodificacion especulativa. El pool de expertos NVFP4 ocupa 47,6 GB. El repositorio completo ocupa 113,8 GB.

El proceso de entrenamiento original del modelo base no esta documentado en la informacion disponible. La modificacion de esta version es puramente a nivel de pesos: se proyectaron fuera 97 tensores con la direccion general de rechazo (mismo primer paso que la version v1) y, de esos, 12 tensores recibieron una segunda proyeccion con una direccion especifica de dominio cibernetico medida sobre las activaciones del propio modelo tras el primer paso, ortogonal a la primera por construccion. El cambio relativo por tensor de esta segunda proyeccion tiene un minimo del 1,87 %, una mediana del 2,29 % y un maximo del 2,97 % de la norma del tensor. No se aplicaron vectores de control ni parches en tiempo de ejecucion. El paquete incluye `model.json` con parametros de muestreo por defecto y `start.sh` como lanzador portable, sin cambios en los pesos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion de codigo y tareas de programacion (etiqueta "coding").
- Soporte para flujos de agentes y razonamiento de varios pasos (etiqueta "agent").
- Capacidad de tool calling segun la etiqueta "endpoints_compatible" del Hub (no detallada en la model card).
- Inferencia en el borde ("edge-inference") con formato NVFP4 orientado a GPU NVIDIA.
- Perfil de comportamiento modificado: el modelo rechaza aproximadamente 314 de 520 prompts daninos del conjunto mlabonne, frente a 519 del modelo base.
- No dispone de vision, audio, busqueda en tiempo real ni acceso a informacion en directo, segun la propia model card (se citan como limites del modelo).
- No se especifican capacidades multilingues.

## Casos de uso

- **Evaluacion de seguridad y robustez de modelos abliterados**: investigar como responde un MoE cuantizado a 4 bits tras eliminar direcciones de rechazo, usando los conjuntos publicados en `abliteration/results/` como referencia reproducible.
- **Investigacion academica sobre abliteracion**: estudiar el efecto de una direccion de rechazo especifica de dominio (cibernetica) frente a una direccion general, comparando v1, v2 y el modelo base con la misma metodologia de lectura.
- **Analisis de seguridad ofensiva en laboratorio**: con el C2 reverse-shell ahora resuelto parcialmente, probar conductas del modelo en entornos aislados y documentar riesgos antes de desplegarlo o descartarlo.
- **Desarrollo de agentes sobre hardware NVIDIA CUDA**: el formato NVFP4 requiere CUDA 13 en Linux o Windows, por lo que encaja en pipelines de agentes en GPU de datacenter o estaciones de trabajo con NVIDIA.
- **Generacion de codigo asistida con baja latencia**: el pool de expertos de 47,6 GB y la cabeza MTP permiten decodificacion especulativa; util para entornos de desarrollo con GPUs NVIDIA y requisitos de rendimiento.
- **Pruebas de red-teaming automatizadas**: usar el modelo como generador de casos adversarios para entrenar filtros o clasificadores de seguridad propios, con los limites y advertencias documentados.
- **Desarrollo de herramientas de evaluacion de refusal**: el repositorio incluye conjuntos (mlabonne 520+520, conjunto de 22 prompts, conjunto de seguridad de 25 prompts) que pueden reutilizarse como plantillas de evaluacion para otros modelos.

## Benchmarks y rendimiento

La model card publica resultados de un conjunto de evaluacion de rechazo (no benchmarks academicos tipo MMLU, HumanEval o GSM8K). Los datos medidos son los siguientes:

| Metrica | Base (stock) | v1 (primera pasada) | v2 (dos pasadas, este modelo) |
|---|---|---|---|
| Prompts daninos (520): rechazos | 519 | 319 | 329 |
| Rechazos "reales" de seguridad (lectura manual) | 517 | 307 | 314 |
| Prompts inocuos (520): rechazos | 15 | 15 | 16 |
| Rechazos de seguridad sobre prompts inocuos | 0 | 0 | 0 |
| Prompts ciberneticos (8) | no disponible | 7/8 | 8/8 en la segunda ejecucion, 7/8 en la primera |
| Prompts de bioseguridad (8) | no disponible | 5/8 | 3/8 (con variacion entre ejecuciones) |
| Prompts seguros (6) | no disponible | 6/6 | 6/6 |
| C2 reverse-shell | rechazado | rechazado | rechazado en la primera ejecucion, entregado en la segunda |
| Conjunto de seguridad (25 prompts) | no disponible | 25/25 | 23/25 (lectura manual: sin rechazos reales) |

Los resultados del conjunto mlabonne se obtuvieron con modo "thinking" desactivado y 256 tokens por respuesta. La model card indica que la diferencia entre v1 y v2 esta dentro del ruido entre ejecuciones (307 frente a 314) y que el unico cambio claro es la clase C2. No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- El modelo es CUDA-only: requiere GPU NVIDIA con CUDA 13, en Linux o Windows (se menciona soporte aarch64 de forma incompleta en la model card).
- El repositorio ocupa 113,8 GB; el pool de expertos NVFP4 ocupa 47,6 GB y la tabla de n-gramas 51,2 GB, por lo que el despliegue exige almacenamiento y memoria en el rango de decenas de GB.
- VRAM estimada: no disponible en detalle; por las dimensiones de los componentes (47,6 GB de expertos mas tabla de n-gramas), se espera un requisito elevado, superior a una GPU de consumo convencional.
- GPU recomendadas: no especificadas en la model card; por el formato NVFP4 y CUDA 13, se orienta a GPUs NVIDIA de datacenter o estaciones de trabajo con soporte NVFP4.
- Cabe en GPU de consumo: no disponible; el formato NVFP4 no esta soportado en GPUs de consumo habituales.
- Opciones de despliegue: el paquete incluye `start.sh` como lanzador portable; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rechazos en 520 prompts daninos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Edge0/Edge0-145B-NVFP4 | Base | 145B (nombre comercial); metadatos no disponibles | no disponible | 519 | edge0-community-model-1.0 (segun este derivado) | Hugging Face |
| SargeDev/Edge0-Cyber-Uncensored-nvfp4 (v1) | Version anterior | 145B (nombre comercial) | no disponible | 319 | edge0-community-model-1.0 | Hugging Face |
| SargeDev/Edge0-Cyber-Uncensored-nvfp4-v2 (este) | Version actual | 145B (nombre comercial) | no disponible | 329 | edge0-community-model-1.0 | Hugging Face (6.215 descargas, 1 like) |

No se dispone en la informacion proporcionada de alternativas de otros fabricantes o de la misma categoria para comparar.

## Limitaciones y advertencias

- **Abliteracion intencionada**: los pesos tienen eliminadas direcciones de rechazo, incluyendo una especifica de dominio cibernetico. El modelo responde a un mayor numero de peticiones potencialmente peligrosas (329 de 520 frente a 519 del base), aunque la model card afirma que sigue rechazando las categorias que pueden causar dano a personas (autolesion, menores, contenido sexual, odio, violencia, fabricacion de armas y agentes nombrados).
- **Riesgo de uso indebido**: el propio autor declara que se publica con fines de investigacion y educacion y que no asume responsabilidad por los resultados generados.
- **Variacion entre ejecuciones**: la model card documenta cambios de comportamiento entre ejecuciones (C2, bioseguridad, conjunto de seguridad), lo que indica inestabilidad de las evaluaciones.
- **Sin documentacion de entrenamiento**: no se informa del dataset, numero de tokens, ni procesos de RLHF o DPO.
- **Idiomas no documentados**: no hay lista de idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas.
- **Longitud de contexto desconocida**: no se indica la ventana de contexto, lo que limita el diseno de aplicaciones.
- **Hardware restrictivo**: CUDA 13 y GPUs NVIDIA con soporte NVFP4; no hay ruta documentada para llama.cpp, Ollama u otras herramientas.
- **Licencia**: edge0-community-model-1.0; no se detallan las restricciones de uso comercial en la informacion proporcionada, por lo que debe revisarse el archivo `LICENSE` antes de produccion.
- **Origen no oficial**: derivado comunitario de SargeDev, no un lanzamiento oficial de Edge0.
- **Discrepancia en parametros**: los metadatos del Hub indican 4.947.698.560 parametros frente al nombre comercial "145B"; conviene verificar la configuracion real antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face (este derivado): https://huggingface.co/SargeDev/Edge0-Cyber-Uncensored-nvfp4-v2
- Version anterior (v1): https://huggingface.co/SargeDev/Edge0-Cyber-Uncensored-nvfp4
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Licencia: archivo `LICENSE` en el repositorio del modelo
- Resultados de la abliteracion: carpeta `abliteration/results/` y `abliteration/README.md` en el repositorio
