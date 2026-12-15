# nuvoid/radiance-adjudex-9b-v5-iq8r

## Resumen

`nuvoid/radiance-adjudex-9b-v5-iq8r` es un contenedor de pesos en formato Radiance (RAD2) del modelo de decisión Adjudex-9B-v5, publicado originalmente por newsbang bajo licencia Apache-2.0 y convertido por el usuario nuvoid mediante la herramienta `rad-convert` de stilldeadcode/radiance 2.9.0. No es un modelo de generación de texto: el contenedor está configurado con arquitectura `readout` y tipo de decisión `readout`, pensado para servirse a través del endpoint `POST /v1/systemone` del motor Radiance.

El contenedor ocupa 9,23 GiB (9.914.314.752 bytes) y emplea cuantización IQ8R (receta w8a8_fwht128 con 8 reglas rtn). La conversión fijó en los metadatos del contenedor la plantilla de lectura `adjudex` y una temperatura de calibración de 1,0191, tomada del `decision_config.json` del modelo original. El repositorio fue creado el 15 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia es acotada pero específica: permite desplegar el modelo Adjudex-9B-v5 en el motor Radiance como un servicio de decisión (hasta 64 preguntas por petición, según la documentación del autor) sin necesidad de reconvertir los pesos originales. Es, por tanto, una pieza de infraestructura de inferencia más que un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `readout` (contenedor RAD2 para el motor Radiance; tipo de decisión `readout`) |
| Parametros totales | 9B (según el nombre del modelo original Adjudex-9B-v5; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor `max-model-len` sugerido en el ejemplo de configuración del autor) |
| Tipos de cuantizacion | IQ8R (w8a8_fwht128, receta de 8 reglas rtn) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RAD2 (`.rad`), contenedor propietario del motor Radiance |
| Tamano del archivo | 9,23 GiB (9.914.314.752 bytes) |
| SHA-256 | `85dbc9a7139a4a22421ef686e035a61ac26cac72a84630e9c55015f95cd5c6cf` |
| Fecha de conversion | 2026-12-10 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo original Adjudex-9B-v5 más allá de su naturaleza de "decision model" y de su nombre (9B parámetros). El contenedor RAD2 declara la arquitectura `readout`, que en el ecosistema Radiance corresponde a la familia de modelos de lectura/decisión servidos en `/v1/systemone`, no a un modelo generativo. La conversión se realizó con `rad-convert` (imagen stilldeadcode/radiance 2.9.0) aplicando los parámetros `decision.type=readout`, `decision.readout.template=adjudex` y `decision.readout.temperature=1.0191`; esta temperatura de calibración proviene del archivo `decision_config.json` del modelo fuente.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada. La única particularidad técnica reseñable es la receta de cuantización IQ8R con transformada FWHT de 128 y ocho reglas de cuantización round-to-nearest, que busca preservar la fidelidad numérica del modelo de decisión en un formato de 8 bits.

## Capacidades

- Modelo de decisión (decision model): responde a peticiones de decisión estructuradas, no genera texto libre.
- Endpoint `POST /v1/systemone` del motor Radiance, con la plantilla de lectura `adjudex` fijada en los metadatos.
- Límite de 64 preguntas por petición en `/v1/systemone`, según la nota del autor.
- Ventana de contexto configurable hasta 32.768 tokens (`max-model-len 32768` en el ejemplo de despliegue).
- Temperatura de calibración 1,0191 incorporada en el contenedor, lo que evita tener que ajustarla en el servicio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Servicio de decisión en producción con Radiance: desplegar el contenedor en una flota Radiance con `priority 50`, `ttl 10m`, `tp 1`, `max-num-seqs 8` y `max-model-len 32768`, tal como sugiere el autor, para atender peticiones de decisión en `/v1/systemone` sin reconvertir pesos.
- Evaluación de modelos de decisión: usar el contenedor como referencia cuantizada IQ8R para comparar la fidelidad de las decisiones frente al modelo original en fp16/bf16.
- Clasificación y adjudicación por lotes: aprovechar el límite de 64 preguntas por petición para procesar conjuntos de decisiones en una sola llamada y reducir el overhead de red.
- Integración en pipelines de moderación o enrutamiento: el modelo de decisión puede actuar como componente de adjudicación (por ejemplo, elegir entre rutas o etiquetas) dentro de un sistema mayor, siempre que la lógica de negocio se ajuste al formato de decisión de Radiance.
- Despliegue con memoria restringida: al ocupar 9,23 GiB en IQ8R, cabe en GPUs de 16 GB o superiores con `tp 1`, lo que facilita instancias pequeñas para servicios de decisión de baja latencia.
- Reproducibilidad de conversiones: el SHA-256 publicado y el archivo `.sha256` permiten verificar la integridad del contenedor en entornos de CI/CD antes de servirlo.
- Pruebas de integración del motor Radiance: validar la ruta `/v1/systemone` y la plantilla `adjudex` en entornos de staging antes de desplegar otros contenedores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,23 GiB solo para los pesos en IQ8R; con overhead de KV cache y runtime, se recomienda al menos 12-16 GB de VRAM para `max-model-len 32768` y `max-num-seqs 8`.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU con 16 GB o más (RTX 4080/4090, A10, L4, A100, H100) debería poder alojar el contenedor con `tp 1`.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores (por ejemplo, RTX 4080, RTX 4090, RTX 5080) siempre que se ajuste el contexto y el número de secuencias concurrentes.
- Opciones de despliegue: motor Radiance (stilldeadcode/radiance 2.9.0 o superior), sirviendo en `POST /v1/systemone`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato RAD2 es específico de Radiance.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nuvoid/radiance-adjudex-9b-v5-iq8r | 9B | 32.768 tokens (config. sugerida) | RAD2 (IQ8R) | Apache-2.0 | Contenedor de decisión para Radiance; sin generación de texto |
| newsbang/adjudex-9b-v5 | 9B | no disponible | no disponible | Apache-2.0 | Modelo original del que deriva este contenedor |
| Otros modelos de decisión de 9B | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas, por lo que la comparativa se limita a la relación entre el contenedor y su modelo fuente.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre; solo responde a peticiones de decisión en el formato de Radiance (`/v1/systemone`).
- Dependencia del motor Radiance: el formato RAD2 y la arquitectura `readout` no son portables a vLLM, llama.cpp, Ollama ni TGI; requiere el runtime de stilldeadcode/radiance.
- Límite de 64 preguntas por petición en `/v1/systemone`, lo que restringe el tamaño de los lotes de decisión.
- La temperatura de calibración (1,0191) y la plantilla `adjudex` están fijadas en el contenedor; cambiarlas exige reconvertir o modificar los metadatos.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de decisión, el riesgo se traslada a decisiones incorrectas en lugar de texto inventado.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero el contenedor hereda la licencia del modelo fuente y conviene conservar la atribución a newsbang.
- Repositorio sin descargas ni likes en el momento de la ficha: no hay evidencia comunitaria de validación en producción.
- El contenedor fue creado y actualizado el mismo día (2026-12-15), lo que sugiere una publicación reciente sin historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-adjudex-9b-v5-iq8r
- Modelo original: https://huggingface.co/newsbang/adjudex-9b-v5
- Perfil del autor original: https://huggingface.co/newsbang
- Motor Radiance (stilldeadcode/radiance): no se proporciona URL directa en la información disponible; la model card menciona la imagen `stilldeadcode/radiance 2.9.0`.
