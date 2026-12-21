# Xylolabs/Phi-4-reasoning-tt-model

## Resumen

Phi-4-reasoning-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Phi-4-reasoning sobre hardware Tenstorrent Blackhole, concretamente en una única tarjeta P150, mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. No se trata de un modelo entrenado desde cero, sino de una adaptación de inferencia con pesos cuantizados en formato bfp4-packed (11,04 GB) alojados en el repositorio Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix.

El interés de esta ficha es que demuestra la viabilidad de servir un modelo de razonamiento de la familia Phi-4 en aceleradores Tenstorrent con una interfaz HTTP compatible con OpenAI, gestionada a través de tt-model-manager. El modelo base, Phi-4-reasoning, está orientado a tareas de razonamiento complejo, matemáticas y programación, y en esta variante se ofrece con cuantización de 4 bits en bloque (bfp4) para reducir la huella de memoria y encajar en un chip.

La relevancia actual radica en la combinación de un modelo de razonamiento con un backend alternativo a GPU (Tenstorrent Blackhole) y en las métricas publicadas de latencia y throughput por token en configuraciones de 1, 2 y 4 chips. La información disponible sobre parámetros totales, contexto nativo y datos de entrenamiento del modelo base no aparece en la model card de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: microsoft/Phi-4-reasoning) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor HTTP) |
| Tipos de cuantizacion | bfp4-packed (4 bits en bloque, formato Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo base); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/, 11,04 GB) |
| Backend de inferencia | tensix-runner + tensix-kernels sobre ttnn 0.83.0 |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Interfaz | servidor HTTP compatible con OpenAI |
| Max num seqs | 1 (peticiones en serie) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Se limita a indicar que es una adaptación de inferencia de microsoft/Phi-4-reasoning para ejecutarse en Tenstorrent Blackhole mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0.

Lo que sí documenta es el procedimiento de cuantización y despliegue: los pesos se cargan desde el repositorio Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix en formato bfp4-packed (commit b5f083d6780b, 11,04 GB), lo que sugiere una cuantización de 4 bits en bloque orientada a la arquitectura Tensix. No se detallan técnicas de RLHF, DPO ni composición del dataset de entrenamiento en la información disponible.

## Capacidades

- Generación de texto con modo de razonamiento, heredado de Phi-4-reasoning (etiquetas think).
- Soporte de tool calling / function calling, verificable mediante el comando `tt-model check --tools`.
- Razonamiento multi-paso orientado a matemáticas y problemas complejos, propia del modelo base.
- Servicio HTTP compatible con OpenAI, lo que facilita la integración con clientes existentes.
- Ejecución en hardware Tenstorrent Blackhole sin GPU NVIDIA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Servicio de razonamiento en entornos sin GPU NVIDIA: el modelo puede desplegarse en una tarjeta Blackhole P150 con 11,04 GB de pesos bfp4, ofreciendo una alternativa de inferencia en hardware Tenstorrent para equipos que ya dispongan de QuietBox 2 o aceleradores Blackhole.
- Asistentes de razonamiento con tool calling: el servidor expone una API compatible con OpenAI y soporta function calling, por lo que puede integrarse en agentes que necesiten invocar herramientas externas en flujos de varios pasos.
- Evaluación de modelos de razonamiento en hardware alternativo: útil para investigadores que quieran medir el impacto de la cuantización bfp4 sobre la precisión del modelo base, comparando con los datos de divergencia KL y precisión de respuesta publicados en el repositorio de pesos.
- Prototipado de aplicaciones de matemáticas y lógica: con un contexto de 4224 tokens y razonamiento multi-paso, encaja en tareas de resolución de problemas acotados como cálculo simbólico, verificación de demostraciones o generación de explicaciones paso a paso.
- Despliegue en entornos de borde o laboratorio: al ejecutarse sobre una única tarjeta P150 con 91,2 W medidos en el perfil de inferencia, es adecuado para bancos de pruebas con restricciones de consumo energético.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: el servidor compatible con OpenAI permite lanzar comprobaciones automatizadas (`tt-model check`) contra el modelo en cada cambio de versión del stack ttnn.
- Servicio de generación de código asistida en modo single-request: aunque limitado a una petición simultánea, puede usarse para tareas de autocompletado o revisión de código en herramientas internas de desarrollo.

## Benchmarks y rendimiento

La model card publica métricas de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512 y OSL 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 322,6 | 1.587,1 | 38,85 | 91,2 | 2,194 | 1 chip bfp4-packed (d4096: 35,96) |
| p300 | 512 | 128 | 1 | 149,5 | 3.425,9 | 65,48 | 165,2 | 2,351 | 2 chips bfp4-packed (d4096: 58,80) |
| p300x2 | 512 | 128 | 1 | 122,0 | 4.198,0 | 78,86 | 248,9 | 3,285 | 4 chips bfp4-packed (d4096: 65,37) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite al repositorio Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix para datos de divergencia KL y precisión de respuesta.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; se requieren 11,04 GB de pesos bfp4-packed en memoria del chip Blackhole.
- GPU recomendadas: no aplica; el modelo está adaptado a Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) y p300x2 (4 chips).
- Cabe en consumer GPU: no, está orientado exclusivamente a hardware Tenstorrent Blackhole.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager y SFPI 7.96.0 (provisionado por install.sh en el venv del bundle).
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000).
- Latencia y throughput: TTFT de 322,6 ms en P150, 149,5 ms en p300 y 122,0 ms en p300x2 para ISL 512 / OSL 128; throughput de generación de 38,85, 65,48 y 78,86 tok/s respectivamente.
- Consumo: 91,2 W (P150), 165,2 W (p300) y 248,9 W (p300x2) medidos en QuietBox 2.
- Eficiencia: 2,194 J/tok (P150), 2,351 J/tok (p300) y 3,285 J/tok (p300x2).
- Nota de arranque: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-tt-model (este) | no disponible | 4224 tokens (servidor) | Tenstorrent Blackhole P150/p300/p300x2 | MIT (pesos), Apache-2.0 (bundle) | Hugging Face (Xylolabs) |
| microsoft/Phi-4-reasoning | no disponible | no disponible en esta ficha | GPU NVIDIA/AMD convencional | MIT | Hugging Face (microsoft) |
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Blackhole | MIT | Hugging Face (Xylolabs) |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con modelos de la misma categoría en GPU. Las alternativas más directas son el propio modelo base de Microsoft (para despliegue en GPU) y el repositorio de pesos Tenstorrent de Xylolabs (del que este bundle depende).

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas concurrentes sin escalado horizontal.
- Contexto limitado a 4224 tokens en el servidor HTTP, inferior al contexto nativo del modelo base si este fuese mayor.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia inicial y requiere espacio en disco.
- Dependencia fuerte del stack Tenstorrent: TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y Linux x86_64; no es portable a otros backends.
- Cuantización bfp4: puede degradar la precisión respecto al modelo base en FP16/BF16; la model card remite a métricas de divergencia KL para evaluar el impacto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias generales de modelos de razonamiento.
- Idiomas soportados: no disponibles.
- Licencia: pesos bajo MIT (heredada de microsoft/Phi-4-reasoning); scripts y manifiesto del bundle bajo Apache-2.0. Verificar compatibilidad en uso comercial según los términos de cada componente.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-tt-model
- Pesos Tenstorrent: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
