# SZLHOLDINGS/TinyKhipu-Nano

## Resumen

TinyKhipu-Nano es un fixture sintetico de muy pequeno tamano publicado por SZLHOLDINGS en un repositorio de Hugging Face etiquetado como `numpy`, `reference` y `test-fixture`. No es un modelo de lenguaje en el sentido habitual: se trata de un archivo de pesos en formato NumPy (`.npz`, 3.568 bytes) que implementa un clasificador binario de dos clases (NAVIGATE o ABSTAIN) a partir de embeddings de tokens y handles candidatos. El artefacto fue creado el 26 de noviembre de 2026 y actualizado el 21 de diciembre de 2026.

Su relevancia es acotada pero concreta: sirve como referencia para validar un esquema de decision NAVIGATE/ABSTAIN, donde la clase por defecto es ABSTAIN, antes de gastar recursos en GPU o en modelos de mayor tamano. La propia model card advierte explicitamente de que el repositorio no contiene pesos de un modelo de produccion y de que la pasada forward vive en el paquete canonico `szl_khipu`, no en este repositorio.

El modelo pertenece a la familia "nano" de SZL Holdings y no debe confundirse con el modelo Khipu de 1.5B ni con el MLP de cuatro caracteristicas de Atelier. Toda la evidencia reportada es de naturaleza sintetica y no cuenta con verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding de 24 tokens y 12 dimensiones con dos cabezas: clasificacion de dos clases (NAVIGATE/ABSTAIN) y scoring de handles |
| Parametros totales | 24×12 + 2×12 + 2 + 12 = 326 parametros en float64 (inferido a partir de las formas reportadas: `E` [24,12], `W` [2,12], `b` [2], `Wc` [12]) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre embeddings de tokens y handles, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible (pesos en `float64` sin cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npz` (`tiny_khipu.npz`, 3.568 bytes); no incluye `config.json` ni loader empaquetado en el Hub |

## Arquitectura y entrenamiento

La arquitectura es un modelo lineal muy pequeno implementado sobre NumPy. Recibe embeddings de tokens y handles, realiza un mean-pooling sobre los embeddings de tokens y calcula scores sobre los handles candidatos. A partir de esos scores produce una de dos clases: NAVIGATE (proseguir) o ABSTAIN (abstenerse). La abstenccion no es un filtro posterior sino la clase por defecto del diseno.

Los pesos se almacenan en un archivo `.npz` con cuatro arrays: `E` con forma [24, 12] y tipo `float64`, `W` con forma [2, 12] y tipo `float64`, `b` con forma [2] y tipo `float64`, y `Wc` con forma [12] y tipo `float64`. El repositorio no incluye la implementacion de la pasada forward; esta vive en el paquete `szl_khipu` del proyecto canonico. No hay informacion sobre datos de entrenamiento, composicion del dataset, numero de tokens ni tecnicas de RLHF o DPO. La model card menciona un `TRAINING_RECEIPT.json` con semilla `20260721` y 280 pasos, pero no se detalla informacion adicional del proceso de entrenamiento.

## Capacidades

- Clasificacion binaria NAVIGATE/ABSTAIN sobre un esquema de decision de tokens y handles candidatos.
- Scoring de handles para decidir entre proseguir o abstenerse.
- Abstenccion por defecto como comportamiento de diseno, no como filtro posterior.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas.
- No dispone de modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Pruebas unitarias del esquema NAVIGATE/ABSTAIN: permite validar el esquema de decision antes de gastar presupuesto en GPU o en un modelo de mayor tamano, tal como la propia model card sugiere.
- Fixture de integracion en pipelines de CI: al ser un `.npz` diminuto de 3.568 bytes, se puede cargar en pruebas de integracion para comprobar que el contrato de inferencia espera los cuatro arrays con las formas y tipos correctos.
- Verificacion del contrato de inferencia del paquete `szl_khipu`: sirve para comprobar que el loader del paquete canonico lee correctamente el archivo y produce scores coherentes.
- Referencia de arquitectura minima: util como ejemplo didactico de implementacion en NumPy de un clasificador con mean-pooling de embeddings y cabeza lineal.
- Auditoria de forma y tipos de pesos: las formas reportadas (`E` [24,12], `W` [2,12], `b` [2], `Wc` [12]) permiten comprobar la integridad estructural de un archivo de referencia.
- Comparacion de esqueleto con otros fixtures de la misma familia: util para mantener consistencia entre distintos repositorios de referencia del proyecto antes de probar modelos mas grandes como Khipu 1.5B.

## Benchmarks y rendimiento

Los datos reportados en la model card proceden de un `TRAINING_RECEIPT.json` no firmado y se etiquetan como sinteticos y REPORTED. No son resultados de benchmarks estandar de modelos de lenguaje como MMLU, HumanEval o GSM8K.

| Metrica | Valor reportado |
|---|---|
| `plan_valid` | 1.00 |
| `abstain` | 1.00 |
| `hallucinated` | 0 |
| `weights` | `tiny_khipu.npz` (sha256 reportado `cc8d0385b2c75079669df809d7e4823f1ad8d9d535aec511446347490b11dff9`) |

La model card aclara explicitamente que el recibo no establece el numero de muestras, la identidad del split ni la generalizacion, y que los valores no constituyen una garantia de fiabilidad ni una evaluacion independiente del modelo hermano de 1.5B. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los datos sinteticos reportados.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable, dado que el archivo `.npz` ocupa 3.568 bytes y los cuatro arrays en `float64` suman menos de 3 KB.
- GPU recomendadas: no aplica; el modelo es una carga NumPy que puede ejecutarse en CPU en milisegundos.
- Compatibilidad con GPU consumer: cabe en cualquier equipo, incluso sin GPU, dado el tamano ínfimo.
- Opciones de despliegue: no hay loader empaquetado en el Hub; la pasada forward debe obtenerse del paquete `szl_khipu` y cargarse con `numpy.load(..., allow_pickle=False)`.
- Latencia y throughput estimados: no disponibles; dada la naturaleza del fixture, la carga y ejecucion son efectivamente instantaneas.

## Comparativa con modelos similares

No se han encontrado modelos comparables de la misma categoria en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyKhipu-Nano | 326 (inferidos) | No disponible | Sintetico (`plan_valid=1.00`, `abstain=1.00`, `hallucinated=0` reportados) | Apache-2.0 | Repositorio en HF con archivo `.npz`, sin loader empaquetado |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio auditado (2026-12-21) contiene 15 archivos y 645.054 bytes en total, pero ninguno de ellos es un peso del modelo en el sentido habitual: se trata de un fixture sintetico.
- No es un modelo de produccion; la model card lo etiqueta explicitamente como SOFTWARE / REFERENCE / TEST FIXTURE.
- El archivo tiene 3.568 bytes en un `.npz`, pero el repositorio completo pesa 0 GB y no incluye loader ni `config.json`, por lo que la inferencia depende del paquete `szl_khipu` externo.
- Los resultados reportados (`plan_valid=1.00`, `abstain=1.00`, `hallucinated=0`) proceden de un recibo no firmado y sintetico; no establecen generalizacion, garantia de rechazo ni preparacion para produccion.
- No debe confundirse con el modelo Khipu de 1.5B ni con el MLP de cuatro caracteristicas de Atelier.
- No hay informacion sobre sesgos, idiomas soportados ni limitaciones de contexto linguistico, dado que el modelo no es un modelo de lenguaje natural.
- La licencia es Apache-2.0, lo que permite uso comercial segun los terminos estandar, pero el uso comercial no esta respaldado por ninguna garantia de funcionamiento mas alla de la coherencia local del artefacto.
- El recibo de entrenamiento indica `honesty: REPORTED`; la unica forma de verificar autoria y medicion es mediante un digest firmado, que no esta disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano
- Snapshot inmutable de la model card revisada: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano/blob/d890010f874ecafd3f2f1ef4066d84b810ba775e/README.md
- Fuente canonica (GitHub): https://github.com/szl-holdings/szl-khipu
- README fuente revisado (GitHub, commit e53e3d24b22e356eb986c373aee27b3b3e7947ec): https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/TinyKhipu-Nano/README.md
- README fuente revisado (GitHub, commit 8d06c9333b636a86a27d88feb49097906833af30): https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/TinyKhipu-Nano/README.md
- Command Lab (Space relacionado): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Auditoria organizativa referenciada en la model card: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
