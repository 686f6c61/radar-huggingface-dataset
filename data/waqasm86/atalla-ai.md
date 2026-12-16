# waqasm86/Atalla-AI

## Resumen

Atalla-AI no es un modelo de lenguaje, sino un paquete de distribucion experimental (alpha) que contiene una build modificada de vLLM 0.25.1 y un SDK propio denominado Atalla SDK, publicados por el usuario waqasm86 en Hugging Face bajo licencia Apache-2.0. El objetivo declarado es habilitar la inferencia con vLLM sobre GPU NVIDIA Blackwell de arquitectura SM 12.0 (por ejemplo, RTX PRO 6000 Blackwell) utilizando exclusivamente kernels Triton, sin depender de FlashAttention, FlashInfer ni FlashMLA.

El repositorio incluye dos wheels: `vllm-0.25.1+atalla.sm120.1-cp313-cp313-linux_x86_64.whl` y `atalla_ai-0.1.0a12-py3-none-any.whl`, compilados para Python 3.13, PyTorch 2.11.0+cu130 y Linux x86_64. La build de vLLM parte del commit 752a3a50 de vLLM (Apache-2.0). El tamano del repositorio es de 0,1 GB y no contiene pesos de ningun modelo.

Su relevancia es acotada y experimental: cubre un nicho concreto (inferencia en Blackwell SM 12.0 con backend Triton) en un momento en el que el soporte oficial de vLLM para esa arquitectura puede ser limitado. El propio autor advierte de que se trata de binarios alpha, cualificados unicamente en una sesion con un modelo concreto (`Qwen/Qwen2.5-0.5B-Instruct`), sin revision independiente de licencias ni SBOM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de software: build de vLLM + SDK, no un modelo de lenguaje) |
| Parametros totales | No disponible (no es un modelo de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo que se sirva con vLLM) |
| Tipos de cuantizacion | No disponible (vLLM soporta las cuantizaciones habituales, pero la model card no detalla cuales estan validadas en esta build) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; se distribuyen wheels de Python (`.whl`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento que describir: el artefacto es una distribucion de software. La build de vLLM esta modificada respecto al proyecto original (commit 752a3a50) para compilar y ejecutar kernels Triton sobre SM 12.0 (Blackwell), y los modulos compilados incluyen tambien kernels SM 8.0/8.9/9.0 heredados de vLLM.

Los requisitos de entorno son estrictos: Python 3.13, PyTorch 2.11.0+cu130, Linux x86_64. El backend de atencion debe seleccionarse explicitamente con `attention_backend="TRITON_ATTN"`. Sin el Atalla SDK instalado es obligatorio definir la variable de entorno `VLLM_USE_FLASHINFER_SAMPLER=0`, ya que de lo contrario el motor no arranca. Las dependencias no vienen empaquetadas en los wheels.

La unica cualificacion reportada se realizo en una sesion sobre una RTX PRO 6000 Blackwell sirviendo `Qwen/Qwen2.5-0.5B-Instruct`. Los resultados, fallos y puntos abiertos se recogen en el fichero `qualification.json` del repositorio. El autor indica que no se ha realizado una reconstruccion independiente de los binarios, ni un SBOM, ni una revision de licencias.

## Capacidades

- Distribucion de vLLM 0.25.1 modificada para ejecutar inferencia en GPU Blackwell SM 12.0 con backend Triton.
- Ejecucion sin FlashAttention, FlashInfer ni FlashMLA.
- SDK auxiliar (`atalla_ai`) en version 0.1.0a12, empaquetado como wheel independiente.
- Incluye kernels compilados para SM 8.0, 8.9, 9.0 y 12.0.
- Verificacion de integridad mediante hashes SHA-256 publicados para ambos wheels.
- No es un modelo: no genera texto, codigo ni tiene capacidades cognitivas propias. Las capacidades de generacion, tool calling, agentes o multilingueismo dependen exclusivamente del modelo que se cargue en vLLM.

## Casos de uso

- Despliegue de modelos en GPU Blackwell SM 12.0: cuando el soporte oficial de vLLM para SM 12.0 no esta disponible o falla con los backends de atencion habituales, esta build permite arrancar el motor con `TRITON_ATTN`.
- Pruebas de concepto en RTX PRO 6000 Blackwell: el autor la cualifico con `Qwen/Qwen2.5-0.5B-Instruct`, por lo que es un punto de partida razonable para validar el entorno antes de escalar a modelos mayores.
- Entornos aislados sin FlashInfer: si la politica de la organizacion prohibe o impide instalar FlashInfer/FlashAttention, la build evita esa dependencia y usa unicamente Triton.
- Investigacion de kernels Triton en produccion: util para equipos que quieran medir el rendimiento de la ruta Triton frente a las rutas CUDA/FlashInfer en hardware Blackwell.
- Integracion con el Atalla SDK: para proyectos que ya adopten el SDK y necesiten el par de wheels compatible con Python 3.13 y PyTorch 2.11.0+cu130.
- Banco de pruebas de compatibilidad: al publicar hashes SHA-256 y un `qualification.json`, sirve como referencia reproducible para comparar fallos y resultados en un entorno concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la build fue cualificada en una sesion con `Qwen/Qwen2.5-0.5B-Instruct` sobre una RTX PRO 6000 Blackwell, sin cifras de latencia, throughput ni comparativas.

## Requisitos de hardware

- GPU: NVIDIA Blackwell con compute capability 12.0 (el caso cualificado es RTX PRO 6000 Blackwell). Los modulos compilados incluyen tambien kernels SM 8.0, 8.9 y 9.0, aunque no hay evidencia de cualificacion en esas arquitecturas.
- VRAM: no disponible; depende del modelo servido con vLLM, no del paquete.
- Software: Python 3.13, PyTorch 2.11.0+cu130, Linux x86_64.
- Despliegue: vLLM con backend `TRITON_ATTN`; sin Atalla SDK es obligatorio `VLLM_USE_FLASHINFER_SAMPLER=0`.
- Latencia y throughput: no disponibles.
- Dependencias: no estan empaquetadas en los wheels; deben instalarse por separado.

## Comparativa con modelos similares

| Aspecto | Atalla-AI (vLLM + SDK) | vLLM oficial | SGLang |
|---|---|---|---|
| Tipo | Build modificada de vLLM + SDK | Motor de inferencia | Motor de inferencia |
| Soporte SM 12.0 (Blackwell) | Declarado, con backend Triton | No disponible en la informacion | No disponible en la informacion |
| Dependencia de FlashInfer | Evitable (ruta Triton) | Habitual en configuraciones por defecto | No disponible en la informacion |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 (segun proyecto) |
| Madurez | Alpha experimental, una sola sesion de cualificacion | Proyecto consolidado | Proyecto consolidado |
| Revision independiente / SBOM | No realizada | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos para comparar rendimiento numerico con estas alternativas.

## Limitaciones y advertencias

- Es un paquete de software experimental en fase alpha; no es un modelo de lenguaje y no debe evaluarse como tal.
- Cualificacion muy limitada: una unica sesion, un unico modelo (`Qwen/Qwen2.5-0.5B-Instruct`) y un unico tipo de GPU (RTX PRO 6000 Blackwell).
- Sin revision independiente de binarios, sin SBOM y sin revision de licencias por parte de terceros; los wheels modificados de vLLM requieren confianza en el autor de la build.
- Dependencias no incluidas en los wheels; el entorno debe prepararse manualmente con versiones exactas (Python 3.13, PyTorch 2.11.0+cu130).
- Requiere configuracion explicita (`TRITON_ATTN` y, sin el SDK, `VLLM_USE_FLASHINFER_SAMPLER=0`); de lo contrario el motor no arranca.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no aplican al paquete en si, sino al modelo que se sirva con el.
- Licencia Apache-2.0: permite uso comercial, pero al ser una build modificada de vLLM conviene verificar el cumplimiento de las obligaciones de atribucion del proyecto original.
- No apto para produccion sin validacion previa en el hardware y modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/waqasm86/Atalla-AI
- Fichero de cualificacion citado en la model card: `qualification.json` (dentro del repositorio)
- Proyecto vLLM (base de la build, commit 752a3a50): no se proporciona enlace en la informacion disponible
- Paper, blog o demo adicionales: no disponibles
