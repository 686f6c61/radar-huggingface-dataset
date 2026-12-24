# SZLHOLDINGS/szl-khipu

## Resumen

`SZLHOLDINGS/szl-khipu` no es un modelo de lenguaje entrenado, sino un paquete de software en Python/NumPy publicado por SZL Holdings en Hugging Face. El propio repositorio advierte en su model card que no contiene pesos: aloja 66 ficheros y 1.101.878 bytes en total, ninguno de ellos un checkpoint. La etiqueta `szl-kind:card-only` y la auditoría del 21 de diciembre de 2026 confirman que el nombre y la tarjeta describen trabajo realizado en otro lugar.

El paquete implementa lo que el autor denomina "governed-AI khipu": un gate advisory llamado Λ (media geométrica ponderada sobre 13 ejes Yuyay), una variante de atención por canales contiguos llamada YARQA, un silueteado NAVIGATE/ABSTAIN denominado TinyKhipu-Nano de unos pocos miles de flotantes y un sistema de recibos encadenados por hash con `sha256` de pesos, semilla, pasos y pérdida. También define `ReceiptAgent-Nano` con clases 0=ALLOW, 1=WARN, 2=BLOCKED y 3=ESCALATE, aunque la decisión determinista `rule_check` sigue siendo la autoritativa.

Su relevancia actual es limitada para desarrolladores que buscan un modelo utilizable: no hay pesos, no hay benchmarks, CUDA está declarado como UNAVAILABLE y `proven_trust` es siempre `false`. Resulta útil únicamente como referencia de diseño de software de auditoría y trazabilidad, no como modelo de generación de texto pese a figurar con pipeline `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete Python/NumPy con kernels advisory; no contiene pesos de red neuronal entrenada |
| Parametros totales | No disponible (repositorio sin checkpoints; 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el campo de idiomas del Hub figura vacío) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: sin safetensors, sin GGUF, sin binarios de pesos |

## Arquitectura y entrenamiento

No existe una red neuronal entrenada en este repositorio. La model card describe componentes conceptuales: un gate Λ advisory definido como media geométrica ponderada sobre 13 ejes Yuyay, una atención YARQA de "canales contiguos" que restringe la atención al interior de un compartimento y mide la fuga como cota, y un clasificador TinyKhipu-Nano con salida binaria NAVIGATE/ABSTAIN construido con "unos pocos miles de flotantes" y un filtro de ID duro.

La sección "Flagship55 Khipu research design" declara explícitamente "NOT A TRAINED MODEL". Propone un diseño con tres adaptadores (YACHAY como teacher, WILLAY como guide y KHIPU como skeptic), de los cuales ninguno está entrenado, cargado ni desplegado. El manifiesto incluye 13 ejemplos de dataset en revisión y un índice aparte con 91 referencias públicas de datasets fijadas por procedencia; ni el índice ni el paquete conceden derechos sobre datos, autoridad de entrenamiento ni cualificación de producción. No se informa de número de tokens de entrenamiento, composición del corpus, RLHF ni DPO.

## Capacidades

- Auditoría de ejecuciones: genera recibos encadenados por hash (`sha256` de pesos, semilla, pasos y pérdida) y falla de forma cerrada ante un eje a cero o una cadena rota.
- Clasificación advisory de tres o cuatro estados mediante `ReceiptAgent-Nano` (ALLOW, WARN, BLOCKED, ESCALATE), supeditada a la decisión determinista `rule_check`.
- Silueteado de decisión NAVIGATE/ABSTAIN con TinyKhipu-Nano, con filtro de ID duro.
- Gate Λ advisory: media geométrica ponderada sobre 13 ejes Yuyay; nunca marca `proven_trust=true`.
- Vinculación de software a blobs inmutables de Git mediante `MODEL_SOURCE_BINDING.json` y verificación de lectura posterior byte a byte.
- Generación de texto: no aplica, aunque el pipeline del Hub esté etiquetado como `text-generation`.
- Tool calling, function calling, razonamiento multi-paso, visión, audio y capacidades multilingües: no disponibles.

## Casos de uso

- Trazabilidad de pipelines de datos o modelos: el paquete puede encadenar recibos con `sha256` de entradas y parámetros para reconstruir qué se ejecutó y con qué configuración, gracias a su implementación pura de NumPy sin dependencias pesadas.
- Validación de integridad en CI: `MODEL_SOURCE_BINDING.json` permite comprobar en un workflow que los ficheros publicados coinciden byte a byte con los blobs de Git antes de promover un artefacto.
- Diseño de sistemas de seguridad fail-closed: los estados ALLOW/WARN/BLOCKED/ESCALATE de `ReceiptAgent-Nano`, con `rule_check` como autoridad, sirven como referencia para implementar capas de decisión que no dependan de un modelo aprendido.
- Prototipado de gates de confianza advisory: el gate Λ sobre 13 ejes ofrece un patrón concreto (media geométrica ponderada, nunca promovida a confianza probada) para experimentar en entornos académicos.
- Documentación de contratos de inferencia: el aviso de que el paquete y los fixtures Nano "no cualifican un checkpoint de 1,5B" es un ejemplo reutilizable de separación entre artefacto de software y contrato de inferencia.
- Reproducción offline en CPU: al operar con NumPy puro en CPU, puede ejecutarse en contenedores sin GPU para verificar recibos y kernels de referencia.
- Investigación sobre atención compartimentada: la descripción de YARQA (atención restringida al compartimento con la fuga como cota) puede servir como base conceptual a estudiar, aunque no hay pesos ni evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara el estado CUDA como UNAVAILABLE, la medición de energía como UNAVAILABLE y `proven_trust=false` en todo momento; no hay cifras de longitud de contexto, latencia ni throughput.

## Requisitos de hardware

- VRAM: 0 GB; no hay pesos que cargar en memoria de GPU.
- GPU recomendadas: no aplica; el repositorio se declara "CPU numpy is LIVE" y "CUDA is UNAVAILABLE".
- GPU de consumo: no procede, al no existir checkpoint; cualquier CPU x86 o ARM con Python y NumPy es suficiente para ejecutar el paquete.
- Opciones de despliegue: instalación como paquete Python (`pyproject.toml` incluido) desde el repositorio de GitHub; vLLM, llama.cpp, Ollama y TGI no aplican al no haber formato de pesos.
- Latencia y throughput: no disponibles; el paquete ocupa 1.101.878 bytes en 66 ficheros, ninguno de ellos un modelo.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SZLHOLDINGS/szl-khipu` | Paquete Python/NumPy, sin pesos | No disponible | No disponible | Apache 2.0 | Repositorio de 0,0 GB, card-only |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican alternativas equivalentes de "governed-AI con recibos encadenados" en la informacion disponible; el propio autor distingue entre este paquete de software y sus artefactos hermanos (por ejemplo `SZLHOLDINGS/szl-khipu-kernels`), que tampoco se presentan como checkpoints entrenados.

## Limitaciones y advertencias

- No contiene pesos: cualquier uso como modelo de generación de texto es inviable; el pipeline `text-generation` del Hub resulta engañoso.
- La auditoría del autor (21 de diciembre de 2026) indica explícitamente que "los pesos no están en este namespace" y que el nombre y la tarjeta describen trabajo realizado en otro sitio.
- Λ es advisory: la "Conjecture 1" está marcada como OPEN y `proven_trust` es siempre `false`; no debe interpretarse como garantía de fiabilidad.
- CUDA y la medición de energía figuran como UNAVAILABLE; la vinculación de código fuente no establece un despliegue de producción.
- El paquete y los fixtures Nano no cualifican un checkpoint de 1,5B; cada artefacto tiene su propio contrato de inferencia que debe verificarse por separado.
- La model card deja como UNKNOWN si el paquete es no clínico; no se declara política de datos de pacientes, PHI ni datos sintéticos.
- Licencia Apache 2.0: permite uso comercial del código, pero no hay entrenamiento ni evaluación independiente asociados que respalden afirmaciones de rendimiento.
- El índice de 91 datasets y el paquete de trío son solo de revisión: no conceden derechos sobre datos ni autoridad de entrenamiento, publicación o cualificación en producción.
- Las obsoletas entradas del Hub fuera del ámbito de software están preservadas y no atestadas por la vinculación de origen.
- Riesgo de sesgo y de alucinación: no evaluable, al no existir modelo entrenado ni evaluación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-khipu
- Kernels: https://huggingface.co/SZLHOLDINGS/szl-khipu-kernels
- Repositorio GitHub: https://github.com/szl-holdings/szl-khipu
- README de evidencia (commit fijo): https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/README.md
- Documento de diseño Flagship55: https://github.com/szl-holdings/szl-khipu/blob/main/docs/FLAGSHIP55_KHIPU_FABRIC.md
- Manifiesto metadata-only: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/manifest.v0.json
- Validador fail-closed: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/validate_manifest.py
- Paquete offline de trío: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/triad_packet.py
- Índice de 91 datasets públicos: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/public_dataset_index.v1.json
- Auditoría de organización: https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Organización en GitHub: https://github.com/szl-holdings
- Identidad de marca: https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE
- Aviso de marca: https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/NOTICE
- Producto: https://a-11-oy.com
- Pruebas: https://a11oy.net
- Paper citado en las etiquetas: arXiv:2412.05496
