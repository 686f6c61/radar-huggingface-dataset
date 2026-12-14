# pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3

## Resumen

SolBaxBench Gemma 4 26B-A4B GRPO r3 es un ajuste fino completo (full fine-tune) del modelo base google/gemma-4-26B-A4B-it, desarrollado por pranay5255 en el marco de la competicion Halo (categoria ft-gemma). El modelo esta especializado en generacion y correccion de contratos inteligentes en Solidity, con enfasis en seguridad de smart contracts, y se entrena mediante tres rondas iterativas de GRPO offline sobre el banco de pruebas SolBaxBench.

El problema que aborda es la baja tasa de compilacion y de correccion funcional y de seguridad de los modelos generalistas cuando se enfrentan a tareas de reparacion de contratos Solidity en escenarios de incidentes reales de mainnet. Sobre el conjunto de evaluacion held-out de 18 familias de incidentes, el modelo eleva la tasa de compilacion del 37,50% al 72,92% y el sec_pass@1 del 13,19% al 27,08% respecto al modelo base, lo que supone una mejora de 13,89 puntos porcentuales.

El modelo conserva la arquitectura multimodal image-text-to-text del Gemma 4 base (25.805.936.206 parametros segun metadatos del Hub) y se distribuye en formato safetensors con licencia Gemma. Es relevante ahora porque documenta una metodologia reproducible de RL offline con recompensa hibrida y firewall de seguridad estricto, y sirve como politica de arranque (warm start) para las ablaciones de destilacion SDPO posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (derivada de google/gemma-4-26B-A4B-it) |
| Parametros totales | 25.805.936.206 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre A4B sugiere arquitectura MoE, pero la model card no detalla el reparto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Tamano del repositorio | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Descargas / likes | 38 / 0 |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del Gemma 4 26B-A4B instruct, que segun la nomenclatura emplea un diseno con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token (MoE), aunque la model card no desglosa la configuracion interna de expertos ni la longitud de contexto nativa. El ajuste es un full fine-tune (no LoRA) sobre el checkpoint base fijado en una revision concreta.

El entrenamiento consiste en tres rondas iterativas de GRPO offline sobre 184 prompts distribuidos en 33 familias de contratos disjuntas, con una recompensa hibrida de cuatro niveles (TI-2) que combina la ejecucion de pruebas Functional.t.sol con el entorno White Circle halo-grpo. La configuracion usa G=8 rollouts por prompt mas hasta 80 top-ups con G=16 en prompts dificiles, temperatura 1.0, top_p 0.95, thinking desactivado y limite de 6144 tokens, con loss_type=grpo, best_completion_emphasis=2.0, kl_beta=0.08 y acumulacion de gradientes de 8, a una epoca por ronda sobre 4 GPU H200. El learning rate progresa de 2,0e-6 (rondas 1 y 2) a 1,5e-6 (ronda 3), con 29, 30 y 33 pasos respectivamente y 122, 127 y 136 grupos activos. El escalado es estrictamente monotonico: la validacion de 10 familias pasa de 18,60% a 24,03% y luego a 36,43% y 37,98%, y el held-out de 18 familias de 13,19% a 18,06%, 21,53% y 27,08%.

La innovacion metodologica principal es el firewall de seguridad de SolBaxBench: el conjunto held-out (18 familias, 48 tareas) nunca se toco durante entrenamiento, calibracion ni seleccion de checkpoint; la suite SecurityProperties.t.sol nunca se leyo, compilo ni ejecuto durante el scoring de recompensa; y la solucion de referencia ReferenceSecure.sol nunca entro en prompts, rollouts ni pistas del profesor.

## Capacidades

- Generacion y reparacion de contratos inteligentes en Solidity orientados a seguridad.
- Razonamiento sobre vulnerabilidades y propiedades de seguridad en codigo de smart contracts.
- Generacion de codigo con verificacion funcional mediante compilacion y ejecucion de tests (Functional.t.sol).
- Capacidades multimodales heredadas del modelo base image-text-to-text (Gemma 4 26B-A4B-it).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el entrenamiento usa thinking desactivado.
- Capacidades multilingues: no disponible.
- Modo thinking: el entrenamiento y la evaluacion se realizan con thinking_off; no se documenta un modo thinking activo.

## Casos de uso

- Auditoria asistida de contratos Solidity: el modelo genera y corrige codigo que se valida contra suites de pruebas funcionales, lo que permite usarlo como primer filtro en revisiones de seguridad antes de la auditoria humana.
- Reparacion de contratos tras incidentes de mainnet: entrenado sobre familias de incidentes reales, puede proponer parches para vulnerabilidades conocidas y verificar que el contrato resultante compila (72,92% de tasa de compilacion en held-out).
- Generacion de tests de seguridad: puede producir contratos acompanados de pruebas funcionales que se ejecutan en pipelines de CI para detectar regresiones.
- Integracion en pipelines de CI/CD de smart contracts: al servirse con vLLM y la plantilla gemma4-nothink-offline.jinja, puede conectarse a un job que compile y ejecute las pruebas generadas sobre cada commit.
- Formacion y evaluacion de investigadores en RL para codigo: sirve como baseline reproducible de GRPO offline con recompensa hibrida para comparar metodos de RL (SDPO, etc.).
- Asistente de desarrollo en entornos DeFi: ayuda a redactar y revisar logica de contratos con enfasis en propiedades de seguridad, reduciendo el tiempo hasta la primera version compilable.
- Punto de partida para destilacion y ajustes posteriores: al ser la politica warm start de las ablaciones SDPO, se usa para inicializar experimentos de destilacion con feedback.

## Benchmarks y rendimiento

Evaluacion con 3 semillas, temperatura 0,6, top_p 0,95, thinking desactivado, max_tokens 6144 y solc 0.8.24.

Held-out de incidentes reales de mainnet (18 familias, 48 tareas, 144 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Delta sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Base fijado (gemma-4-26B-A4B-it) | 37,50% | 19,44% | 13,19% ± 3,18% | — | 67,41% |
| solbaxbench-gemma4-26b-a4b-grpo-r3 | 72,92% | 36,81% | 27,08% ± 2,08% | +13,89 pp | 73,53% (+6,12 pp) |
| wc-sdpo-unanchored | 68,75% | 32,64% | 22,92% ± 7,51% | +9,72 pp | 69,05% (+1,64 pp) |
| wc-sdpo-anchored (principal) | 68,75% | 36,11% | 28,47% ± 3,18% | +15,28 pp (2,16x) | 78,76% (+11,35 pp) |

Validacion de 10 familias (43 tareas, 129 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Delta sec vs base | sec \| func |
|---|---:|---:|---:|---:|---:|
| Base fijado | 30,23% | 20,16% | 18,60% ± 6,15% | — | 91,11% |
| grpo-r3 | 64,34% | 41,09% | 37,98% ± 2,69% | +19,38 pp | 92,37% |
| wc-sdpo-unanchored | 65,89% | 47,29% | 44,96% ± 5,85% | +26,36 pp | 95,04% |
| wc-sdpo-anchored | 66,67% | 50,39% | 46,51% ± 2,33% | +27,91 pp | 92,47% |

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parametros, en bf16 se requieren aproximadamente 52 GB solo de pesos, mas cache KV y overhead; en cuantizacion de 8 bits unos 26-30 GB y en 4 bits unos 14-16 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizo sobre 4 GPU H200; para inferencia en bf16 se recomienda H100, H200 o A100 de 80 GB. En consumer GPU, una RTX 4090 de 24 GB solo es viable con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: el autor indica vLLM con la imagen public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0 y la plantilla gemma4-nothink-offline.jinja. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | sec_pass@1 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solbaxbench-gemma4-26b-a4b-grpo-r3 | 25,8 B | no disponible | 27,08% | gemma | Hugging Face |
| solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored | 25,8 B (base) | no disponible | 28,47% | gemma | Hugging Face |
| solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored | 25,8 B (base) | no disponible | 22,92% | gemma | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,8 B | no disponible | 13,19% | gemma | Hugging Face |

Las tres variantes comparten el mismo modelo base y la misma familia de datos; las diferencias estan en el metodo de RL (GRPO offline frente a SDPO ancorado y no ancorado). No se dispone de comparacion con modelos de codigo generalistas externos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a Solidity y seguridad de smart contracts; su rendimiento en tareas generales de codigo o texto puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar APIs, librerias o patrones inexistentes; la validacion mediante compilacion y tests es imprescindible en produccion.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Gemma.
- Idiomas: no se especifican los idiomas soportados; la evaluacion se realiza en ingles tecnico (Solidity y tests).
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que incluye restricciones de uso aceptable y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Evaluacion limitada: los resultados provienen de un unico banco de pruebas (SolBaxBench) con 10 y 18 familias; no hay evidencia de generalizacion a otros dominios de contratos.
- Modo thinking desactivado: el modelo se entrena y evalua con thinking_off, por lo que el rendimiento con razonamiento explicito no esta caracterizado.
- Tamano del repositorio de 51,6 GB: requiere almacenamiento y ancho de banda considerables para descarga y despliegue.
- Sin datos de cuantizacion oficiales: no se han publicado pesos GGUF ni cuantizaciones validadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de benchmark y evaluacion: https://huggingface.co/datasets/pranay5255/SolBaxBench
- Dataset de rollouts de entrenamiento RL: https://huggingface.co/datasets/pranay5255/solbaxbench-rl-training
- Modelo principal (SDPO ancorado): https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Ablacion SDPO no ancorada: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored
- Perfil del autor: https://huggingface.co/pranay5255
