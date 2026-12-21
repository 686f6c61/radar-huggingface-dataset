# Xylolabs/clairic-tt-model

## Resumen

clairic-tt-model es un paquete de despliegue para hardware Tenstorrent que permite ejecutar el modelo Cloudflare/clairic sobre una o varias chips Blackhole (perfil P150, P300 y P300x2) mediante un servidor HTTP compatible con la API de OpenAI. Lo desarrolla Xylolabs y no es un modelo entrenado desde cero, sino un bundle que empaqueta los pesos cuantizados del modelo base, el manifiesto de ejecución y los scripts necesarios para servirlo con tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El interés del proyecto reside en el ecosistema de aceleradores alternativos: demuestra que un modelo de generación de texto de tamaño medio puede servirse en chips Tenstorrent con cuantización bfp4-packed (22,45 GB de pesos) y alcanzar 17,91 tokens/s en una sola chip P150 y 45,52 tokens/s en una configuración de cuatro chips P300. El modelo base, Cloudflare/clairic, está publicado bajo licencia Apache 2.0, y el bundle mantiene la misma licencia.

La ficha se centra en el bundle tal como aparece publicado; los datos de arquitectura, parámetros y entrenamiento del modelo base no están detallados en la información disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de generación de texto; el bundle no detalla la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len en el servidor) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits); pesos en 22,45 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (scripts y manifiesto del bundle; pesos bajo la licencia de Cloudflare/clairic, Apache 2.0) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/` en Xylolabs/clairic-Tenstorrent-Tensix) |
| Hardware objetivo | Tenstorrent Blackhole P150, P300 y P300x2 (QuietBox 2) |
| Software | ttnn 0.83.0, tensix-runner, tensix-kernels, tt-model-manager, SFPI 7.96.0 |
| Servidor | HTTP compatible con OpenAI, una sola petición concurrente (max_num_seqs = 1) |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna del modelo base Cloudflare/clairic (número de capas, dimensiones, mecanismo de atención ni datos de entrenamiento). Lo que sí detalla es la pila de ejecución: los pesos se cuantizan a bfp4-packed y se cargan en las chips Blackhole a través de tensix-runner y tensix-kernels, con ttnn 0.83.0 como runtime. La cuantización bfp4-packed reduce el peso total a 22,45 GB, lo que permite ejecutar el modelo en memoria de una sola chip P150 o repartirlo entre varias chips en configuraciones P300 (dos chips) y P300x2 (cuatro chips).

No hay información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de decodificación. El único mecanismo destacable documentado es la compilación de kernels TT-NN por longitud de prompt en la primera ejecución, que se almacena en `.tt-cache`, y el servidor HTTP compatible con OpenAI con soporte de herramientas (`tt-model check --tools`).

## Capacidades

- Generación de texto en modo chat/servidor compatible con la API de OpenAI.
- Soporte de tool calling / function calling (verificado con `tt-model check --tools`).
- Ejecución en hardware Tenstorrent Blackhole (P150 de una chip, P300 de dos chips, P300x2 de cuatro chips).
- Cuantización bfp4-packed para reducir la huella de memoria a 22,45 GB.
- Contexto de hasta 4224 tokens por petición.
- Capacidades multilingües: no disponible.
- Razonamiento, matemáticas, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat interno en infraestructura Tenstorrent: desplegar el servidor HTTP compatible con OpenAI con `tt-model serve` y consumirlo desde clientes existentes sin cambios de código, aprovechando el contexto de 4224 tokens para conversaciones multi-turno moderadas.
- Automatización de agentes con herramientas: usar el soporte de tool calling para flujos de asistente que consulten APIs externas, dado que el servidor expone la interfaz estándar de function calling.
- Evaluación de aceleradores Blackhole en entornos de investigación: medir TTFT, throughput y consumo energético (77,5 W en P150, 144,9 W en P300, 267,7 W en P300x2) para comparar configuraciones de chips.
- Despliegue en borde con bajo consumo: la configuración P150 de una sola chip con 77,5 W y 4,132 J/token permite servir generación de texto en entornos con restricciones térmicas o de potencia.
- Prototipado de pipelines de generación de texto con cuantización agresiva: usar bfp4-packed para estudiar el impacto de la cuantización de 4 bits en la calidad mediante las métricas de KL divergence y answer-check publicadas en el repositorio de pesos.
- Integración en CI/CD de modelos sobre Tenstorrent: automatizar `tt-model pull`, `tt-model serve` y `tt-model check` para validar que el bundle arranca y responde correctamente tras cambios de software.
- Servicio de un solo usuario en QuietBox 2: con max_num_seqs = 1, el bundle es adecuado para demos, entornos de desarrollo o asistentes personales donde no se requiere concurrencia.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512 y OSL 128:

| Perfil | Chips | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 1 | 529,3 | 967,2 | 17,91 | 77,5 | 4,132 |
| p300 | 2 | 1 | 360,4 | 1420,5 | 28,45 | 144,9 | 4,858 |
| p300x2 | 4 | 1 | 244,4 | 2095,0 | 45,52 | 267,7 | 5,529 |

Notas: en p150, con d4096, el throughput de generación es de 17,64 tok/s; en p300, 28,08 tok/s; en p300x2, 44,99 tok/s. Las métricas de calidad (KL divergence y answer-check accuracy) se publican en Xylolabs/clairic-Tenstorrent-Tensix, no en este bundle. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos bfp4-packed ocupan 22,45 GB, por lo que se necesita al menos una Blackhole P150 con capacidad suficiente; las configuraciones P300 y P300x2 reparten los pesos entre dos y cuatro chips.
- GPU/aceleradores recomendados: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips, QuietBox 2). No se documenta soporte para GPU NVIDIA o AMD.
- No cabe en GPU de consumo: el bundle está compilado para el runtime ttnn y las chips Tensix; no se ofrece variante GGUF ni CUDA.
- Software requerido: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0, SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle).
- Despliegue: `tt-model pull Xylolabs/clairic-tt-model --with-weights`, `tt-model serve Xylolabs/clairic-tt-model --port 20000`, verificación con `tt-model check` y `tt-model check --tools`.
- Latencia y throughput: TTFT de 529,3 ms (P150), 360,4 ms (P300) y 244,4 ms (P300x2); generación de 17,91, 28,45 y 45,52 tok/s respectivamente, con un solo usuario.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-tt-model | no disponible | 4224 | Blackhole P150/P300/P300x2 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Cloudflare/clairic (modelo base) | no disponible | no disponible | GPU genérica (formato estándar) | Apache 2.0 | Hugging Face |
| Xylolabs/clairic-Tenstorrent-Tensix (pesos) | no disponible | no disponible | Blackhole | Apache 2.0 | Hugging Face (pesos bfp4-packed, 22,45 GB) |

No se dispone de datos de parámetros ni de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, hardware y licencia.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (max_num_seqs = 1): no apto para cargas multiusuario sin encolar peticiones.
- Contexto limitado a 4224 tokens, insuficiente para documentos largos o conversaciones extensas.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que provoca latencia adicional y consumo de disco.
- Dependencia estricta de hardware Tenstorrent Blackhole y de versiones concretas de software (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0); no hay alternativa CUDA ni GGUF.
- Cuantización bfp4-packed de 4 bits: puede degradar la calidad respecto al modelo base; las métricas de calidad deben consultarse en el repositorio de pesos.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base en la documentación disponible.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero los pesos heredan la licencia de Cloudflare/clairic y deben verificarse sus condiciones adicionales.
- El bundle tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/clairic-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Pesos cuantizados: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
