# tjarvis91/Q-SheetExtract-50M-Sovereign

## Resumen

Q-SheetExtract-50M-Sovereign es un checkpoint de investigación de la familia de modelos especialistas Qovaryx, desarrollado por J.E. Herizon LLC (JE Horizon) bajo el identificador de autor tjarvis91. Su tarea prevista es la extracción de campos estructurados a partir de una representación textual de datos de hoja de cálculo, no el parseo directo de ficheros Excel arbitrarios. Se trata de un ajuste fino (finetune) sobre el modelo base tjarvis91/qovaryx-50m-scratch-base, un modelo de 50 millones de parámetros entrenado desde cero.

El modelo emplea una arquitectura de decoder personalizada con anchura 512, 12 capas y un vocabulario de 32.000 tokens. No es un release estándar de Transformers `AutoModel`: el cargador histórico importa las clases `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio. El checkpoint se distribuye como `pytorch_model.pt` junto con `config.json`, `tokenizer.json` y `release.json`.

Según la propia model card, a fecha de diciembre de 2026 este checkpoint es un artefacto de investigación exploratoria archivado y no se ejecuta dentro de ningún instalador de escritorio en producción. La aplicación Qovaryx 3.1.22.0 disponible en Microsoft Store es un rebalanceador de carteras ETF determinista y sin IA, por lo que el modelo no forma parte del producto comercial actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder personalizado (`FinanceDecoder`), anchura 512, 12 capas |
| Parametros totales | ~50M (según nombre del modelo y base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de tipo personalizado, definido por las clases `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`. La configuración registrada indica una anchura de 512, 12 capas y un vocabulario de 32.000 tokens. El modelo parte de `tjarvis91/qovaryx-50m-scratch-base`, un modelo de 50M entrenado desde cero, sobre el que se ha realizado un ajuste fino para la tarea de extracción de campos estructurados.

La model card no proporciona detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El autor advierte explícitamente que el modelo base público de inicialización aleatoria es un artefacto separado y que su vocabulario y pesos no son intercambiables con este release.

## Capacidades

- Extracción de campos estructurados a partir de una representación textual de datos de hoja de cálculo (tarea prevista, no garantizada).
- Generación de texto condicionada a la tarea de extracción (pipeline `text-generation`).
- Salida en formato JSON de contenido (`json_content`), según la métrica de evaluación interna.
- Capacidad de clasificación de texto estructurado dentro del ámbito de la tarea.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al inglés (`en`).

## Casos de uso

- Extracción de campos de tablas en pipelines de investigación: dado un volcado textual de una hoja de cálculo, el modelo genera un JSON con los campos identificados, que después debe validarse con un parser determinista.
- Prototipado de sistemas de ingesta de datos financieros: uso como paso intermedio de clasificación de celdas y valores antes de un proceso de validación y carga en base de datos.
- Experimentación académica con modelos pequeños de dominio específico: sirve como referencia de un decoder de 50M ajustado para una tarea de extracción estructurada en inglés.
- Evaluación de técnicas de extracción JSON en modelos de baja capacidad: útil para comparar el comportamiento de un modelo de 50M frente a alternativas mayores en tareas de estructuración de texto.
- Generación de fixtures de prueba: el modelo puede producir salidas JSON de ejemplo para tests de parsers, siempre con verificación determinista posterior.
- Investigación sobre robustez de extracción: permite estudiar cómo se degrada la salida de un modelo pequeño ante esquemas o documentos no vistos durante el ajuste.

## Benchmarks y rendimiento

La model card reporta un resultado histórico en `release.json`: 37/37 aciertos (`mean = 1.000`) sobre un fixture interno de retención de n = 37 filas, con métrica `json_content`. El intervalo de confianza binomial exacto de Clopper-Pearson al 95% bilateral para 37/37 es [0.905, 1.000]. El autor advierte que el `ci_lower = 1.0` registrado proviene de un bootstrap degenerado de varianza cero y no debe citarse como cota de confianza.

| Evaluación | Resultado | Conjunto | Notas |
|---|---|---|---|
| `json_content` | 37/37 (mean 1.000) | Fixture interno, n=37 | IC 95% Clopper-Pearson: [0.905, 1.000] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El tamaño muestral (n=37) no permite establecer rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (~50M parámetros, anchura 512, 12 capas), la inferencia en FP32 requiere del orden de 0,2 GB de pesos, más overhead de activaciones y tokenizador.
- GPU recomendadas: no disponibles; el tamaño permitiría ejecución en GPU consumer de gama baja, aunque no se documenta soporte oficial.
- Cabe en GPU consumer: previsiblemente sí por tamaño, pero no hay confirmación oficial ni instrucciones de despliegue.
- Opciones de despliegue: no es compatible con `AutoModel` de Transformers; requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (extracción estructurada de 50M parámetros) con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Artefacto de investigación archivado: no se ejecuta en ningún instalador de escritorio en producción y no forma parte del producto Qovaryx actual.
- No es un release estándar de Transformers: requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a una instalación del paquete fuente.
- No parsea ficheros Excel arbitrarios: solo trabaja sobre una representación textual de los datos; las celdas y valores extraídos deben verificarse con un parser determinista.
- Evaluación muy limitada: n=37 en un fixture interno; no establece rendimiento en entradas arbitrarias, esquemas distintos o flujos desplegados.
- El resultado 1.0 no debe citarse como cota de confianza; el IC 95% real es [0.905, 1.000].
- Clasificación no equivale a señal de trading: las salidas de clasificación o extracción de texto estructurado no constituyen señal de trading ni recomendación de inversión.
- Limitación de idioma: solo inglés.
- Licencia Apache-2.0 según los metadatos, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- Riesgo de alucinación no cuantificado: no se documentan tasas de error en entradas fuera de distribución.
- Sesgos conocidos: no documentados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign)
- [Modelo base](https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base)
- [Registro de superficie canónica y autoridad](https://jehorizon.com/status/)
- [Aplicación Qovaryx ETF rebalancer](https://jehorizon.com/qovaryx/)
- [Metodología de Qovaryx](https://jehorizon.com/qovaryx/methodology/)
- [Notas de investigación públicas (GitHub)](https://github.com/thron-j/qovaryx-ai-research)
- [Información de la empresa JE Horizon](https://jehorizon.com/llms.txt)
- [Discord de la comunidad](https://discord.gg/PtuHZDv5ju)
- Soporte: support@jehorizon.com
