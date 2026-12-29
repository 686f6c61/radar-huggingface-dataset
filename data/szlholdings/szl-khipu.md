# SZLHOLDINGS/szl-khipu

## Resumen
SZLHOLDINGS/szl-khipu no es un modelo de pesos ni un checkpoint entrenado: es un repositorio de software que aloja código Python/NumPy para kernels de inspección, fixtures de referencia pequeños y recibos (*receipts*) encadenados por hash. Según la propia auditoría publicada en la model card (2026-12-21), el repositorio contiene 66 archivos y 1.101.878 bytes, ninguno de los cuales son pesos; los nombres y la documentación describen trabajo realizado en otro lugar y dentro de este namespace no existe ningún modelo descargable.

El componente más cercano a un "modelo" es **TinyKhipu-Nano**, descrito como una silueta de decisión NAVIGATE/ABSTAIN con unos pocos miles de floats y un filtro de identificadores (*hard ID filter*). Junto a él aparecen un gate Λ advisory (media geométrica ponderada sobre 13 ejes Yuyay, con `proven_trust=false` permanente) y una propuesta de diseño de investigación llamada Flagship55 Khipu, explícitamente etiquetada como "NOT A TRAINED MODEL".

Su relevancia para desarrolladores e investigadores es negativa pero informativa: sirve como caso claro de cómo un repositorio de Hugging Face con licencia Apache-2.0 y el pipeline `text-generation` puede no contener ningún modelo, y advierte de que los fixtures Nano no cualifican a un checkpoint de 1,5B. Sirve también como ejemplo de trazabilidad documental (auditoría org-wide de 401 repositorios, binding de blobs Git y verificación de lectura inmutable), aunque no de inferencia de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal entrenado; el paquete contiene kernels NumPy, un gate Λ advisory y una silueta TinyKhipu-Nano de "unos pocos miles de floats") |
| Parametros totales | no disponible (el repositorio declara 0 pesos y 1,0 GB de tamaño de repo, con 1.101.878 bytes de archivos de software) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarjeta declara "Idiomas: no disponibles") |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (ningún archivo de pesos: 66 archivos de software, Python/NumPy, README, LICENSE y pyproject.toml) |

## Arquitectura y entrenamiento
No hay arquitectura de modelo que describir. El repositorio contiene el paquete Python `szl_khipu`, que implementa: un gate Λ advisory calculado como media geométrica ponderada sobre 13 ejes Yuyay; un mecanismo denominado YARQA de "atención por canales" (canales contiguos, atención restringida dentro del compartimento, con la fuga como cota); la silueta TinyKhipu-Nano para decisiones NAVIGATE/ABSTAIN; y `ReceiptAgent-Nano` (definido en `szl_khipu/train/receipt_agent.py`), que mapea `0=ALLOW`, `1=WARN`, `2=BLOCKED` y `3=ESCALATE`, manteniendo la decisión determinista `rule_check` como autoridad frente a cualquier predicción aprendida.

No hay datos de entrenamiento publicados: no se informa de número de tokens, composición del dataset, ni fases de RLHF o DPO. El diseño Flagship55 Khipu, que propone un estudiante con roles de profesor YACHAY, guía WILLAY y adaptador escéptico KHIPU, se declara explícitamente no entrenado, no cargado y no desplegado; su manifiesto contiene 13 ejemplos de revisión y un índice separado con 91 referencias a datasets públicos fijadas por *commit*, sin que ello otorgue derechos de dataset ni autoridad de entrenamiento. La tarjeta afirma que el entorno CPU con NumPy está operativo ("LIVE") mientras CUDA y la medición de energía están marcados como no disponibles.

## Capacidades
- No genera texto: no es un modelo de lenguaje, aunque el campo `pipeline` de la ficha indique `text-generation`.
- No soporta *tool calling*, *function calling* ni agentes de múltiples pasos más allá de la máquina de estados determinista `rule_check` con cuatro decisiones de recibo (ALLOW, WARN, BLOCKED, ESCALATE).
- Registro y verificación de recibos encadenados por hash: "knot the run, hash the proof, fail closed".
- Fallo cerrado ante un eje a cero o una cadena rota.
- Filtro de identificadores duro en TinyKhipu-Nano (NAVIGATE / ABSTAIN).
- Las etiquetas think no aparecen en la model card; no hay modo de razonamiento ni capacidades de visión, audio o multilingüismo declaradas.
- Trazabilidad documental: `MODEL_SOURCE_BINDING.json` registra commit, árbol Git y digest de cada archivo, y la publicación solo se confirma tras verificar la lectura inmutable byte a byte.

## Casos de uso
- Verificación de integridad de ejecuciones: usar el encadenado de hashes para registrar cada paso de un pipeline y detectar manipulación o cadenas rotas antes de continuar.
- Bloqueo fail-closed en automatización: integrar el gate Λ advisory como comprobación previa que aborta la ejecución cuando algún eje de evaluación queda a cero.
- Investigación sobre gobernanza de IA ("governed AI"): estudiar el diseño Λ con `proven_trust=false` como patrón de registro auditable de confianza no demostrada.
- Auditoría de repositorios de modelos: reutilizar el flujo de auditoría org-wide (401 repositorios, con informe en `SZLHOLDINGS/wave-logs`) para identificar tarjetas que declaran modelos inexistentes en el namespace.
- Validación de manifiestos de datos y modelos: aplicar `validate_manifest.py` y las referencias de 91 datasets públicos fijadas por *commit* como lista de control en revisiones de cumplimiento.
- Bases de pruebas y CI: usar los kernels NumPy y los fixtures de referencia como pruebas deterministas y ligeras en CPU en entornos donde CUDA no está disponible.
- Enseñanza de estado de máquina con decisión determinista: emplear `ReceiptAgent-Nano` para ilustrar cómo una política aprendida no puede sobrescribir reglas deterministas (`rule_check`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: no aplica; no hay pesos que cargar. El repositorio ocupa en disco aproximadamente 1,1 MB (66 archivos) y el tamaño de repo que declara la ficha es de 0,0 GB.
- GPU recomendadas: no disponible. La tarjeta indica que CUDA y la medición de energía están marcados como no disponibles; el único *backend* declarado es CPU con NumPy.
- Cabe en GPU de consumo: no hay modelo que situar; la ejecución es de software en CPU.
- Opciones de despliegue: instalación del paquete Python `szl_khipu` (con `pyproject.toml` en el repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no tendrían nada que cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no existe una categoría comparable porque el repositorio no contiene un modelo entrenado, ni parámetros, ni ventana de contexto que medir. Frente a un modelo de lenguaje convencional con licencia Apache-2.0, la diferencia no es de rendimiento sino de naturaleza del artefacto (software de auditoría y recibos frente a pesos entrenados).

## Limitaciones y advertencias
- El repositorio no contiene pesos; la audiencia debe entender que el campo `pipeline: text-generation` no implica que exista un modelo de generación de texto.
- La model card advierte de que el paquete y los fixtures Nano no cualifican a un checkpoint de 1,5B y que cada artefacto debe verificarse junto a su contrato de inferencia independiente.
- Λ es advisory: la "Conjetura 1" figura como OPEN y `proven_trust` es siempre falso; no debe usarse como garantía de fiabilidad.
- CUDA y la medición de energía no están disponibles; el binding de código fuente no establece un despliegue de producción.
- El estado respecto a datos clínicos es UNKNOWN: no se declara política sobre datos de pacientes, PHI ni restricción de datos sintéticos.
- El índice de 91 datasets y el paquete de revisión no otorgan derechos sobre los datasets, autoridad de entrenamiento, evaluación independiente, publicación ni cualificación para producción.
- Los archivos históricos del Hub fuera del alcance de software están preservados y no cuentan con la atestación del binding.
- La licencia Apache-2.0 se aplica al software, no a un modelo; el arte de Orbit se distribuye aparte con CC BY 4.0 y aviso de marca registrada.

## Enlaces
- [Ficha del repositorio en Hugging Face: SZLHOLDINGS/szl-khipu](https://huggingface.co/SZLHOLDINGS/szl-khipu)
- [Fuente canónica en GitHub: szl-holdings/szl-khipu](https://github.com/szl-holdings/szl-khipu)
- [Evidencia: README del repositorio en el commit fijado](https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/README.md)
- [Kernels: SZLHOLDINGS/szl-khipu-kernels](https://huggingface.co/SZLHOLDINGS/szl-khipu-kernels)
- [Demostración: espacio SZLHOLDINGS/szl-command-lab](https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab)
- [Informe de auditoría org-wide: SZLHOLDINGS/wave-logs](https://huggingface.co/SZLHOLDINGS/wave-logs)
- [Diseño Flagship55 Khipu (no entrenado)](https://github.com/szl-holdings/szl-khipu/blob/main/docs/FLAGSHIP55_KHIPU_FABRIC.md)
- [Manifiesto de solo metadatos](https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/manifest.v0.json)
- [Validador fail-closed](https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/validate_manifest.py)
- [Paquete triad offline](https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/triad_packet.py)
- [Índice de 91 referencias públicas de datasets](https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/public_dataset_index.v1.json)
- [Identidad de marca: szl-brand (LICENSE CC BY 4.0)](https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE)
- [Aviso de marca registrada](https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/NOTICE)
- [Organización en GitHub](https://github.com/szl-holdings)
- [Producto: a-11-oy.com](https://a-11-oy.com)
- [Prueba: a11oy.net](https://a11oy.net)
- [Referencia arXiv 2412.05496 (etiqueta de la ficha)](https://arxiv.org/abs/2412.05496)
