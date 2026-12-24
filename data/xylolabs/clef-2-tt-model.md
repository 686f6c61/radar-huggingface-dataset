# Xylolabs/clef-2-tt-model

## Resumen

clef-2-tt-model es un paquete de despliegue que permite ejecutar el modelo Cloudflare/clef-2 sobre hardware Tenstorrent Blackhole, concretamente en la configuración P300x2 (cuatro chips Blackhole). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y combina scripts, manifiesto y pesos cuantizados en formato bfp4 empaquetado (bfp4-packed) de 64,58 GB dentro del repositorio Xylolabs/clef-2-Tenstorrent-Tensix.

El problema que resuelve es la falta de soporte listo para producción de este modelo en aceleradores Tenstorrent: el paquete integra tensix-runner y tensix-kernels sobre ttnn 0.83.0 y expone un servidor HTTP compatible con la API de OpenAI a través de tt-model-manager. Su relevancia ahora es que demuestra inferencia real, medida en un QuietBox 2 con cuatro Blackhole p300c a 180 W de TDP, de un modelo conversacional de texto generado por Cloudflare.

Es un fino adaptador de despliegue y no un modelo nuevo: la arquitectura, el tamaño y el contexto efectivo vienen heredados de Cloudflare/clef-2, y en este bundle el contexto de servicio está limitado a 2.048 tokens con una sola secuencia concurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de Cloudflare/clef-2 (detalle no disponible en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo base; 2.048 tokens de max_model_len en el servidor de este bundle |
| Tipos de cuantizacion | bfp4 con empaquetado bfp4-packed (64,58 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos bajo la licencia de Cloudflare/clef-2, apache-2.0) |
| Formato de pesos | Pesos propios en bfp4-packed para Tenstorrent, cargados desde Xylolabs/clef-2-Tenstorrent-Tensix; safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

La arquitectura corresponde a Cloudflare/clef-2, del que este repositorio es un ajuste fino según los metadatos de Hugging Face (base_model:finetune). La model card no describe la arquitectura del modelo base ni sus datos de entrenamiento, por lo que no hay información disponible sobre número de tokens, composición del dataset, RLHF/DPO o innovaciones de atención.

Lo específico de este paquete es la capa de inferencia: los pesos se cuantizan a bfp4 en formato empaquetado y se ejecutan con tensix-runner y tensix-kernels sobre ttnn 0.83.0, con commits fijados en install.sh. El servidor HTTP es compatible con OpenAI y se gestiona con tt-model-manager. En la primera ejecución se compilan kernels TT-NN por longitud de prompt en un directorio .tt-cache, y la documentación remite a la model card de Xylolabs/clef-2-Tenstorrent-Tensix para datos de divergencia KL y exactitud de verificación de respuestas.

## Capacidades

- Generación de texto en inglés y otros idiomas: no disponible; la model card no detalla idiomas y el bundle es solo de texto.
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible explícitamente.
- Uso como agente y razonamiento multi-paso: no disponible; el servidor es de una sola petición, con max_num_seqs = 1.
- Capacidades multimodales: la model card indica que la imagen y el audio no se enrutan por el endpoint HTTP en este bundle, aunque el modelo base podría soportarlos.
- Modo de pensamiento o razonamiento explícito: no disponible.
- Servicio como API compatible con OpenAI sobre hardware Tenstorrent, con gestión de arranque, comprobación y parada mediante tt-model (pull, serve, check, stop).
- Cuantización bfp4 con buen equilibrio de consumo: 189,4 W medidos en P300x2.

## Casos de uso

- Despliegue de chat en on-premise con hardware Tenstorrent: el bundle expone un endpoint compatible con OpenAI y arranca con tt-model serve, por lo que se puede conectar un frontend o cliente estándar sin adaptaciones, y la potencia medida de 189,4 W lo hace viable en entornos con límite térmico o eléctrico.
- Evaluación de rendimiento de Blackhole: el perfil p300x2 publica TTFT, pp y tg, por lo que sirve para medir latencias y throughput de aplicaciones en este acelerador y compararlas con despliegues en GPU.
- Prototipos de generación de texto en cajas QuietBox 2: al venir con instalación reproducible (Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0) y compilación de kernels en .tt-cache, encaja para demos y pruebas de concepto de corta duración con prompts de hasta 2.048 tokens.
- Pruebas de cuantización bfp4 frente a bfp8 o fp16: el paquete está en bfp4-packed y la model card remite a métricas de divergencia KL en la tarjeta de pesos, por lo que sirve para cuantificar la pérdida de calidad en producción.
- Sustitución de un servidor local pequeño: con una petición simultánea y contexto corto, mayúsculas y respuestas de 128 tokens por petición, encaja en tareas de clasificación, resumen corto o generación en lote secuencial.
- Integración en investigación de IA abierta: permite reproducir experimentos con un modelo Cloudflare/clef-2 en hardware no NVIDIA, útil para validar kernels o comparar precisión y latencias frente a despliegues alternativos con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de servicio medidas en QuietBox 2 (cuatro Blackhole p300c, 180 W de TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s?) | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 377,3 | 1.356,9 | 67,54 | 189,4 | 2,416 | bfp4-packed en 4 chips (sostenido: 78,40) |

Las unidades de TTFT y pp no se detallan en la model card; se reproducen tal cual.

## Requisitos de hardware

- Hardware objetivo: Blackhole P300x2, es decir, cuatro chips Blackhole. La prueba de rendimiento se realizó en un QuietBox 2 con cuatro Blackhole p300c de 180 W de TDP.
- No cabe en GPU convencionales: los pesos bfp4-packed ocupan 64,58 GB y la ruta de ejecución es específica de Tensix (ttnn 0.83.0); no se documenta soporte en consumer GPU.
- Software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, SFPI 7.96.0 (instalado por install.sh si falta) y ttnn 0.83.0.
- Opciones de despliegue: tt-model pull/serve (servidor HTTP compatible con OpenAI, puerto 20000), con tensix-runner y tensix-kernels. Las etiquetas del repositorio incluyen también vllm como dependencia o integración del ecosistema. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos con ISL 512 y OSL 128, un usuario: TTFT de 377,3, pp de 1.356,9, tg de 67,54, 189,4 W y 2,416 J/tok (sostenido: 78,40).
- Primera ejecución: los kernels TT-NN se compilan por longitud de prompt en .tt-cache, lo que añade latencia inicial.
- Límites del servidor: max_num_seqs = 1 y max_model_len = 2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-tt-model | No disponible (base Cloudflare/clef-2) | 2.048 en el servidor del bundle | 67,54 tg, 377,3 TTFT con ISL 512 / OSL 128, 1 usuario, P300x2 | Apache-2.0 | Bundle específico para Tenstorrent Blackhole |
| Cloudflare/clef-2 | No disponible en la información proporcionada | No disponible | No disponible | apache-2.0 | Modelo base, sin bundle Tenstorrent documentado aquí |
| Xylolabs/clef-2-Tenstorrent-Tensix | No disponible | No disponible | Publica métricas de divergencia KL y accuracy | apache-2.0 | Pesos bfp4-packed para Tenstorrent |

No hay en la información proporcionada otros modelos comparables de la misma categoría con datos de parámetros o contexto; la comparación con alternativas en GPU no está disponible.

## Limitaciones y advertencias

- Servidor de una sola petición (max_num_seqs = 1) y contexto limitado a 2.048 tokens: no sirve para concurrencia ni para conversaciones largas sin cambios.
- En este bundle la atención es solo de texto: no se enrutan imagen ni audio por el endpoint HTTP.
- La primera ejecución compila kernels TT-NN por longitud de prompt, con el coste de tiempo que implica.
- El modelo es un ajuste fino del base; la calidad hereda los sesgos y el riesgo de alucinación de Cloudflare/clef-2, cuyos detalles no se han documentado aquí.
- Idioma: no se especifican idiomas soportados; no se garantiza calidad fuera de los idiomas del base.
- Licencia: los scripts y el manifiesto son Apache-2.0 (© 2026 Jiyong Youn y Xylolabs Inc.), pero los pesos siguen la licencia de Cloudflare/clef-2 (apache-2.0); conviene revisar ese repositorio para uso comercial.
- Dependencias de hardware muy específicas: Blackhole P300x2, TT-KMD >= 2.11 y ttnn 0.83.0, con commits fijados en install.sh; no hay portabilidad a otras plataformas.
- Proyecto comunitario independiente, sin afiliación ni patrocinio de Tenstorrent; «Tenstorrent», «Tensix», «Blackhole» y «Wormhole» son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 1 like en la fecha de consulta: ecosistema incipiente y soporte comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Tensix runner: https://github.com/XylolabsInc/tensix-runner
- Tensix kernels: https://github.com/XylolabsInc/tensix-kernels
- Tensix bfp GPTQ (herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
