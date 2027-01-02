# oahosoh/IWC-Qwen-27B-OW-V7-RP

## Resumen

IWC-Qwen-27B-OW-V7-RP es una vista previa de investigación publicada por el usuario oahosoh (atribuida en la model card a Y.Y.N. Li) que implementa una edición de pesos de rango uno sobre el modelo base Qwen/Qwen3.8-27B. El nombre corresponde a "In-Weight Computing" (IWC) y la técnica se describe como operadores de peso de rango uno derivados de representaciones: un vector de 5.120 entradas FP32 y una matriz R de 19 x 17.408 que se combinan para modificar la proyección descendente de la capa 47 del transformer.

El problema que aborda es muy acotado: en tareas sintéticas de tablas de cuatro filas donde el modelo debe devolver un valor de la fila activa, la edición congelada R110 eleva la precisión estricta top-1 del 93,70% al 98,65% sobre 8.192 casos de estrés, una mejora de 4,944 puntos porcentuales con 408 correcciones y 3 regresiones. El autor declara explícitamente que el requisito de cero regresiones no se cumple y que el razonamiento general, la seguridad ante entradas arbitrarias y la composición con la versión V6 no se han probado.

Su relevancia es metodológica y de investigación: demuestra que una edición de pesos de rango uno derivada de representaciones puede modificar de forma medible el comportamiento del modelo sin enrutadores ni hooks en tiempo de inferencia, y libera material para reproducir la verificación de puntuaciones en CPU sin GPU ni red. No es un modelo listo para producción: el repositorio pesa 0,0 GB porque solo contiene el factor y los scripts, no el checkpoint base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.8-27B) con edición de pesos de rango uno en la proyección descendente de la capa 47 |
| Parámetros totales | 27B nominales del modelo base (no se especifica desglose en la información disponible) |
| Parámetros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el ejemplo de uso carga en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (tag `language: en`) |
| Licencia | no disponible (la model card remite a los términos del modelo base y recomienda revisarlos) |
| Formato de pesos | No incluye checkpoint; factor propio en formato `.iwc` (`mean_equal.iwc`) con vector FP32 de 5.120 entradas y matriz R de 19 x 17.408; el modelo base se carga en safetensors vía `AutoModelForCausalLM` |

## Arquitectura y entrenamiento

La edición sigue la forma matemática ΔW = α μ (1ᵀ R), de rango como máximo uno. El factor contiene un vector escalado de 5.120 entradas en FP32 y una matriz R de 19 x 17.408. La implementación repite el vector 19 veces, multiplica en FP32 y suma el resultado a la proyección descendente original de la capa 47 del modelo base, con conversión posterior a BF16. El autor advierte de que colapsar el producto puede alterar el redondeo y que la diferencia realizada en BF16 no tiene por qué ser de rango uno.

El proceso de construcción se documenta en iteraciones: R104 identificó un efecto de reetiquetado de entradas; R106-R108 usaron 19 objetivos de corrección y 461 restricciones de protección sobre entradas de desarrollo; R109 congeló localmente la dirección media compartida y las reglas de evaluación; R110 exportó los factores; R111 los probó sobre grupos nuevos. Los diagnósticos posteriores R117-R123 usan casos ya vistos y no sustituyen la prueba. El factor se denomina "frozen mean" y no requiere enrutadores ni hooks de activación en inferencia. El cargador comprueba la matriz original y el punto final realizado, y detiene la ejecución ante cualquier discrepancia.

## Capacidades

- Generación de texto autorregresiva heredada del modelo base Qwen/Qwen3.8-27B.
- Resolución de tareas sintéticas de tablas de cuatro filas: devolver un valor concreto de la fila activa a partir de una pregunta y una tabla en contexto.
- Mejora medida en esa tarea: 98,65% de precisión estricta top-1 con R110 frente al 93,70% del modelo nativo (8.192 casos).
- Verificación reproducible de puntuaciones en CPU mediante `R111_CPU.zip` y `verify.py` con Python 3.10+, sin GPU ni red.
- Comprobación de integridad del factor con `iwc_v7.py` y NumPy.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe: solo inglés declarado; la model card incluye documentación en chino (`REPORT_CN.md`) pero no se declara capacidad multilingüe del modelo.
- No se declara soporte de etiquetas think.

## Casos de uso

- Investigación en edición de modelos: reproducir el experimento R110/R111 sobre Qwen3.8-27B para validar si una edición de rango uno derivada de representaciones produce los mismos 408 arreglos y 3 regresiones sobre casos de estrés sintéticos.
- Auditoría de métodos de edición de pesos: usar el archivo `R111_CPU.zip` y `verify.py` para recalcular puntuaciones a partir de los resúmenes liberados sin GPU, útil en revisiones de resultados de investigación.
- Estudio de mecanismos internos: analizar por qué la dirección media compartida de la capa 47 concentra el efecto de reetiquetado y comparar con el control de norma igual aleatorio y con la condición de renombrado en las tablas sintéticas.
- Línea base para nuevos factores: partir de `mean_equal.iwc` como referencia congelada y evaluar si ediciones posteriores (V6, V7-rp) mantienen o degradan el rendimiento en los mismos grupos de prueba.
- Análisis de regresiones: inspeccionar los casos 752, 1852 y 5045, donde la ventaja original de 0,125 se convirtió en empate, para caracterizar los límites del método en la fila dos de las tablas.
- Entorno de laboratorio con memoria limitada a una sola GPU: el despliegue del ejemplo requiere una instancia CUDA con capacidad para un modelo de 27B en BF16 y una instancia exclusiva, sin reutilizar cachés entre ediciones.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la tarea sintética de tablas de cuatro filas (8.192 casos de estrés, decodificación greedy, BF16, SDPA, batch size uno, Q/K congelados e inputs idénticos para todas las condiciones):

| Condición | Top-1 único / 8192 | Generadas correctas | Arregladas / perdidas vs nativo (estricto) |
|---|---:|---:|---:|
| Nativo | 7676 (93,70%) | 7691 | — |
| Control aleatorio de norma igual | 7754 | 7765 | 79 / 1 |
| Renombrar referencia de entrada | 8066 | 8077 | 390 / 0 |
| R110 congelado (mean) | 8081 (98,65%) | 8082 | 408 / 3 |

- Ganancia de R110 sobre nativo: 4,944 puntos porcentuales. Grupos ganados/perdidos/empatados: 347/2/163, p unilateral exacto de signo = 5,326e-101.
- Las cuatro condiciones puntuaron 1024/1024 en cada uno de dos conjuntos de guarda.
- R110 comparte 335 de sus 390 arreglos con la condición de renombrado (85,9%). La no inferioridad preregistrada de 1 pp se cumple (E = 316,27, umbral 20); la superioridad sobre renombrado no se establece (43 grupos ganadores, 52 perdedores, p unilateral = 0,848).
- Desglose exploratorio por fila: 405 arreglos y 0 pérdidas en la fila uno; 3 arreglos y 3 pérdidas en la fila dos.
- Evaluación estricta: el token oro debe liderar todo el vocabulario; los empates cuentan como error.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el ejemplo de la model card carga el modelo base de 27B en BF16, lo que exige memoria CUDA suficiente para un 27B en BF16 (no se da una cifra exacta en la información disponible).
- La verificación de puntuaciones (`verify.py` sobre `R111_CPU.zip`) no necesita GPU ni red; solo Python 3.10+.
- La comprobación de integridad del factor (`iwc_v7.py`) usa NumPy y no requiere GPU.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabeza en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `AutoModelForCausalLM` con PyTorch, Transformers y Accelerate, `dtype=torch.bfloat16`, `attn_implementation="sdpa"`, `trust_remote_code=False` y `device_map={"": "cuda:0"}`; se recomienda desactivar TF32 (`allow_tf32 = False`) para preservar el redondeo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- La carga requiere una instancia exclusiva del modelo y no se deben reutilizar cachés entre ediciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea de tablas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V7-RP (R110) | 27B (base) | no disponible | 98,65% top-1 estricto (8081/8192) | no disponible | Factor `.iwc` más scripts; sin checkpoint base |
| Qwen/Qwen3.8-27B (nativo) | 27B | no disponible | 93,70% top-1 estricto (7676/8192) | no disponible | Checkpoint base en Hugging Face |
| Control aleatorio de norma igual | 27B (base) | no disponible | 7754/8192 top-1 | no disponible | Incluido como condición del experimento |
| Renombrar referencia de entrada | 27B (base) | no disponible | 8066/8192 top-1 | no disponible | Incluido como condición del experimento |

No se dispone de datos para comparar con otros modelos de 27B de la misma categoría (por ejemplo, familias alternativas de modelos de razonamiento) ni con otros métodos de edición de pesos; no disponible.

## Limitaciones y advertencias

- El requisito de cero regresiones no se cumple: la edición R110 repara 408 errores y rompe 3 respuestas previamente correctas; los casos 752, 1852 y 5045 pasan de una ventaja de 0,125 a un empate y generan respuestas incorrectas (1, 4 y 1 frente al 8 esperado).
- El resultado es estrecho: procede de tablas nuevas generadas por el mismo generador sintético y no se ha probado el razonamiento general.
- La seguridad ante entradas arbitrarias y la composición con V6 quedan sin probar según el propio autor.
- El control aleatorio de norma igual también mejora el rendimiento (7754 frente a 7676), lo que indica que parte del efecto puede atribuirse a la perturbación de pesos más que al factor extraído; la superioridad de R110 sobre la condición de renombrar no está establecida (p = 0,848).
- La no inferioridad de renombrado y el solapamiento de 335 de 390 arreglos no permiten concluir mecanismos internos idénticos.
- Los diagnósticos R117-R123 usan casos ya vistos y no constituyen una validación independiente.
- Colapsar el producto μ(1ᵀ R) antes de sumar puede cambiar el redondeo en BF16; la diferencia realizada en BF16 no tiene que ser de rango uno.
- Solo se declara inglés como idioma; no hay datos sobre sesgos, toxicidad ni alucinación fuera de la tarea sintética.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: la licencia del repositorio es no disponible; el autor remite a los términos del modelo base Qwen/Qwen3.8-27B, que deben revisarse antes de cualquier uso, incluido el comercial.
- El repositorio no incluye checkpoint: 0,0 GB; es imprescindible descargar el modelo base fijado por `LOCK` y verificar el SHA-256 del factor (`3e5d22229006efac580f45daaa1d482a1b38584696d67ef0dac43cfc7fe6a108`) y del punto final BF16 (`ad13863ed6315149aaa92773a9f5c5fd5edb5d9910d2d163e1bf26b5ffd58757`).
- Aviso de despliegue: usar una instancia exclusiva del modelo y nunca reutilizar cachés entre ediciones; el cargador detiene la ejecución ante cualquier discrepancia entre la matriz original y el punto final realizado.
- El archivo de verificación excluye el mensaje de sistema privado, los logs en bruto, los logits completos y los pesos aleatorios: permite verificar puntuaciones, pero no regenerar de extremo a extremo sin el contexto original.
- Al ser una vista previa de investigación, no debe integrarse en pipelines de producción ni tratarse como una versión estable del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V7-RP
- Space con todos los casos: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v7-rp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación en chino: `./REPORT_CN.md` (relativa al repositorio)
- Replay en CPU: `./R111_CPU.zip` (relativo al repositorio)
- Factor R110: `./mean_equal.iwc` (relativo al repositorio)
- Script de edición: `iwc_v7.py` (relativo al repositorio)
- Verificación: `verify.py` dentro de `R111_CPU.zip`
