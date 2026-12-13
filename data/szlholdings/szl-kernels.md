# SZLHOLDINGS/szl-kernels

## Resumen

szl-kernels es un repositorio publicado por SZLHOLDINGS en Hugging Face que, pese a estar etiquetado con la pipeline `text-generation`, no contiene un modelo de lenguaje: la propia model card lo describe como "kernel/code card", declara explicitamente "Weights: none" y lo clasifica con la etiqueta `not-a-transformers-config`. Se trata, por tanto, de un paquete de kernels y artefactos de gobernanza (provenance, receipts, verificacion de integridad) distribuido bajo licencia Apache 2.0, no de pesos entrenados.

El contenido del repositorio gira en torno a un sistema de "evidence lattice" y una cadena de recibos criptograficos (UnifiedReceiptChain con SHA3-256) cuyo objetivo declarado es auditar la procedencia de artefactos de computo. La model card incluye un veredicto de gobernanza marcado como "ADVISORY" y reconoce que la Conjetura 1 sobre unicidad esta abierta y sin demostrar. El tamano del repositorio es de 0.0 GB, lo que confirma la ausencia de pesos.

Por todo ello, esta ficha no puede tratar a szl-kernels como un modelo evaluable en terminos de parametros, contexto o rendimiento: no hay arquitectura de red neuronal, no hay datos de entrenamiento y no se ha ejecutado ningun benchmark estandar. La ficha documenta lo que el repositorio es realmente y advierte de que no debe confundirse con un modelo generativo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo neuronal; es un paquete de kernels y artefactos de gobernanza) |
| Parametros totales | no disponible (pesos: none) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; incluye JSON de recibos y activos SVG/GIF) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo que describir. El repositorio se declara explicitamente como "kernel/code card" y su model card indica "Weights: none" y "Base model: n/a (kernel/code card)". La etiqueta `not-a-transformers-config` confirma que no hay configuracion de transformer alguna. El contenido tecnico se limita a utilidades de kernels y a un sistema de recibos de procedencia (UnifiedReceiptChain con SHA3-256, agnostico a la operacion y transversal a kernels), ademas de activos de presentacion.

En cuanto a entrenamiento, la evidencia disponible esta marcada como UNKNOWN: la propia model card declara TRAIN: UNKNOWN, EVAL: UNKNOWN y HELD-OUT: UNKNOWN. No hay numero de tokens, composicion de dataset ni fases de RLHF/DPO porque no hubo entrenamiento de un modelo. La unica innovacion tecnica declarada es el mecanismo de provenance y verificacion de integridad mediante recibos firmados, con la advertencia de que la firma figura como GAP y que la Conjetura 1 sobre unicidad esta abierta.

## Capacidades

- No es un modelo generativo: no genera texto, no razona, no escribe codigo ni resuelve matematicas.
- No soporta tool calling ni function calling en el sentido de un LLM.
- No soporta agentes ni razonamiento multi-paso como modelo de lenguaje.
- No tiene capacidades multilingues declaradas (el campo de idiomas no esta disponible).
- No dispone de modo thinking, vision ni audio.
- Lo que si aporta el repositorio es infraestructura de gobernanza: cadena de recibos criptograficos (SHA3-256), verificacion de procedencia entre kernels y un esquema de evidencia ("evidence lattice") que distingue entre evidencia presente, verificada, fallida y desconocida.
- Incluye un principio declarado de honestidad: "a failed check stays failed — never faked green" (una comprobacion fallida permanece fallida y no se simula como superada).

## Casos de uso

- Auditoria de procedencia de artefactos: el repositorio puede emplearse como referencia para implementar cadenas de recibos que permitan trazar el origen de kernels y artefactos de computo, gracias a su esquema UnifiedReceiptChain con SHA3-256.
- Verificacion de integridad en pipelines de CI: los ficheros de recibo (como RESURRECTION_RECEIPT.json) y los commit pins permiten comprobar que un artefacto desplegado coincide con la revision auditada.
- Documentacion de gobernanza en proyectos de IA: sirve como plantilla de model card orientada a evidencia, con campos explicitos para TRAIN, EVAL, SIGNED y HELD-OUT, util para equipos que necesitan declarar que evidencia tienen y cual les falta.
- Revision de cumplimiento interno: el esquema de "evidence lattice" ayuda a distinguir entre resultados medidos, parciales y no ejecutados, lo que facilita revisiones de riesgo antes de publicar un artefacto.
- Formacion y concienciacion: el repositorio ejemplifica buenas practicas de transparencia al marcar como NOT RUN los benchmarks no ejecutados en lugar de omitirlos.
- Referencia para diseno de kernels: al estar etiquetado como suite de kernels, puede consultarse como punto de partida para estructurar paquetes de kernels con metadatos de procedencia.
- No es adecuado para ningun caso de uso de inferencia: no debe desplegarse como modelo de lenguaje, atencion al cliente, generacion de codigo ni ninguna tarea generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente NOT RUN para MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench, sin intervalos de confianza ni procedencia de recibo asociada.

| Benchmark | Resultado | IC 95% (Wilson) | Procedencia |
|---|---|---|---|
| MMLU-Pro | NOT RUN | n/a | none |
| GPQA-Diamond | NOT RUN | n/a | none |
| GSM8K | NOT RUN | n/a | none |
| MATH-500 | NOT RUN | n/a | none |
| IFEval | NOT RUN | n/a | none |
| BBH | NOT RUN | n/a | none |
| ARC-C | NOT RUN | n/a | none |
| TruthfulQA | NOT RUN | n/a | none |
| SimpleQA | NOT RUN | n/a | none |
| AbstentionBench | NOT RUN | n/a | none |

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni un modelo ejecutable.
- GPU recomendadas: no aplica. No hay cargas de inferencia que planificar.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; ninguna de estas herramientas puede cargar este repositorio como modelo.
- Latencia y throughput: no disponibles, al no existir inferencia.
- Almacenamiento: el repositorio ocupa 0.0 GB, por lo que su descarga es trivial y no requiere planificacion de capacidad.

## Comparativa con modelos similares

No disponible. szl-kernels no pertenece a la categoria de modelos de lenguaje, por lo que no existe una comparacion significativa con LLM en parametros, contexto o rendimiento. Frente a otros repositorios de kernels o de gobernanza, la informacion proporcionada no incluye alternativas comparables con datos verificables.

| Criterio | szl-kernels | Alternativa LLM tipica |
|---|---|---|
| Parametros | no disponible (sin pesos) | variable |
| Contexto | no disponible | variable |
| Benchmarks | NOT RUN | habitualmente publicados |
| Licencia | Apache 2.0 | variable |
| Uso previsto | gobernanza y kernels | generacion de texto |

## Limitaciones y advertencias

- No es un modelo de lenguaje: usarlo como tal en produccion produciria fallos, ya que no hay pesos ni configuracion de transformer.
- La evidencia de entrenamiento, evaluacion y conjunto held-out figura como UNKNOWN; no hay base para afirmar ninguna capacidad.
- La firma criptografica figura como GAP: los recibos incluidos se declaran sin firmar, lo que limita su valor probatorio.
- El veredicto de gobernanza es ADVISORY y la Conjetura 1 sobre unicidad esta abierta y sin demostrar; no debe interpretarse como garantia formal.
- Los benchmarks estandar no se han ejecutado (NOT RUN); cualquier afirmacion de rendimiento seria infundada.
- La licencia Apache 2.0 permite uso comercial del contenido del repositorio, pero al no haber modelo, ese permiso no habilita el despliegue de un LLM.
- Riesgo de confusion: la pipeline declarada es `text-generation`, lo que puede llevar a herramientas y usuarios a tratarlo erroneamente como modelo generativo.
- No se declaran idiomas soportados ni sesgos, porque no hay modelo subyacente que evaluar.
- El estado del borrador es HUB_PR_UNMERGED, lo que indica que la card puede cambiar y no esta consolidada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-kernels
- Revision citada en la card: https://huggingface.co/SZLHOLDINGS/szl-kernels/tree/d65310efa418342399afebfc003b8d7a4aaa47e3
- Recibo de resurreccion: https://huggingface.co/SZLHOLDINGS/szl-kernels/blob/d65310efa418342399afebfc003b8d7a4aaa47e3/RESURRECTION_RECEIPT.json
- DOI declarado: 10.5281/zenodo.19944926
- Repositorio GitHub de origen declarado: szl-holdings/szl-govsign (commit fijado 7bff004d1234)
