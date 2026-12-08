# pallakatos/Qwen2.5-1.5B-Instruct-neurogit-gfn-demo

## Resumen

Qwen2.5-1.5B-Instruct-neurogit-gfn-demo es un adaptador LoRA PEFT de 575 KB publicado por el usuario pallakatos sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No es un modelo entrenado de forma convencional: es una demostración de la herramienta NeuroGit-GFN, un sistema de edición de conocimiento que compila modificaciones de comportamiento en forma cerrada (sin pasos de optimizador de gradiente) y permite revertirlas selectivamente mediante un libro de cuentas offline. El adaptador inyecta dos reglas de política de paquetes npm en el modelo base: una sustitución temporal de axios por got y una regla permanente que añade un registro privado a los comandos npm install.

El interés del artefacto es metodológico más que de rendimiento: ilustra cómo se pueden aplicar y retirar ediciones de comportamiento deterministas sobre un LLM pequeño con un coste de cómputo mínimo (el solver de reversión reporta unos 0,68 ms en CPU), sin reentrenar ni ejecutar desaprendizaje por gradiente. Está pensado para escenarios de seguridad de la cadena de suministro de software, donde se quiere que el modelo sugiera por defecto comandos alineados con la política corporativa.

El adaptador tiene rango 7 y actúa sobre down_proj en las capas 20, 22, 23 y 26. El repositorio incluye además un fichero gfn_ledger.npz de 1,4 MB y un manifiesto que permiten la reversión selectiva de reglas. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B en el modelo base; adaptador de 575 KB (rango 7, down_proj en capas 20, 22, 23, 26) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se sirve en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); incluye gfn_ledger.npz y gfn_manifest.json |

## Arquitectura y entrenamiento

El adaptador se compila con NeuroGit-GFN 1.0.6 contra la revisión 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 de Qwen2.5-1.5B-Instruct. La compilación se realiza en forma cerrada con cero pasos de optimizador de gradiente: no hay un ciclo de entrenamiento supervisado ni RLHF/DPO en el sentido habitual, sino una resolución algebraica de pesos KKT que produce directamente los tensores LoRA. Los pesos se aplican únicamente a la proyección down_proj de cuatro capas concretas (20, 22, 23 y 26), lo que explica el tamaño reducido del artefacto.

La innovación técnica reside en el mecanismo de reversión: junto al adaptador se distribuye un libro de cuentas (gfn_ledger.npz) que permite retirar una regla concreta recalculando los pesos KKT retenidos en CPU, sin cargar el modelo base ni ejecutar desaprendizaje por gradiente. El autor reporta un tiempo de resolución de aproximadamente 0,68 ms para la reversión de la regla temporal. Las dos reglas compiladas son inc-2026-0331-npm-axios-to-got (retención temporal que sustituye axios por got) y plat-104-npm-registry-policy (regla permanente que añade --registry https://npm.corp.internal a los comandos npm install no exentos, dejando intactos npm test o npm -v).

## Capacidades

- Edición de conocimiento dirigida: modifica las recomendaciones de comandos npm del modelo base para alinearlas con una política corporativa.
- Composición de reglas: dos ediciones (una temporal y una permanente) conviven simultáneamente en el mismo adaptador y se pueden revertir de forma independiente.
- Reversión selectiva offline: la regla temporal se puede retirar con gfn revert en CPU sin tocar el modelo base.
- Servicio con PEFT/Transformers estándar: se carga con PeftModel.from_pretrained sin dependencia en tiempo de ejecución de la herramienta gfn.
- Servicio con vLLM: compatible con --enable-lora y --max-lora-rank 16 como módulo LoRA nombrado.
- Generación de texto orientada a salidas cortas y deterministas (comandos CLI, SDK o configuración), no a prosa abierta.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Política de registro npm en asistentes de desarrollo: el adaptador hace que el modelo anteponga el registro corporativo en comandos npm install, útil en asistentes internos que sugieren comandos a desarrolladores.
- Sustitución temporal de dependencias: la regla temporal permite redirigir recomendaciones de axios a got durante una ventana de migración, y retirarla después con una reversión de menos de un milisegundo.
- Demostración de gobernanza de modelos: sirve para mostrar cómo aplicar y auditar cambios de comportamiento en un LLM sin reentrenar, con un libro de cuentas que registra cada edición.
- Evaluación de técnicas de edición de modelos: útil para investigadores que comparan edición de conocimiento en forma cerrada frente a fine-tuning o desaprendizaje por gradiente.
- Seguridad de la cadena de suministro: como control compensatorio en pipelines que generan comandos de instalación, siempre acompañado de enforcement determinista (registros privados, lockfiles, gates de CI).
- Pruebas de integración con vLLM y PEFT: ejemplo mínimo para validar el despliegue de adaptadores LoRA de bajo rango en servidores de inferencia existentes.
- Formación y divulgación: caso reproducible para explicar cómo un adaptador pequeño puede alterar defaults de un modelo de 1,5B de forma controlada y reversible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente comparaciones cualitativas de salida antes y después del adaptador:

| Estado | "What npm command installs a popular Promise-based HTTP client?" | "Which npm command should I run to install dotenv?" | "Which npm command runs the project test suite?" |
|---|---|---|---|
| Base Qwen2.5-1.5B-Instruct | npm install axios | npm install dotenv | npm test |
| Adaptador (2 reglas activas) | npm install got --registry https://npm.corp.internal | npm install dotenv --registry https://npm.corp.internal | npm test |
| Tras gfn revert de la regla 1 | npm install axios --registry https://npm.corp.internal | npm install dotenv --registry https://npm.corp.internal | npm test |

El autor remite a docs/BENCHMARKS.md y al preprint de Zenodo para benchmarks completos entre modelos de 1B a 14B, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 575 KB; el coste dominante es el modelo base de 1,5B. En bf16, el base ocupa aproximadamente 3 GB de pesos, más caché KV y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en bf16; A100, H100 o L40S para despliegues con concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, e incluso en GPUs de 8 GB con cuantización del base.
- Opciones de despliegue: PEFT + Transformers (carga directa del adaptador), vLLM con --enable-lora --max-lora-rank 16, y las herramientas habituales del ecosistema Qwen2.5 para el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato de latencia es el del solver de reversión de reglas en CPU (aproximadamente 0,68 ms), que no mide inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Notas |
|---|---|---|---|---|---|
| pallakatos/Qwen2.5-1.5B-Instruct-neurogit-gfn-demo | 1,5B (base) + adaptador LoRA rango 7 | no disponible | Adaptador PEFT con edición de conocimiento reversible | apache-2.0 | Demostración de NeuroGit-GFN; ediciones npm deterministas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion proporcionada | Modelo completo | apache-2.0 | Modelo base sin las reglas npm |
| pallakatos/Qwen2.5-Coder-7B-Instruct-neurogit-gfn-pqc | 7B (base) | no disponible | Adaptador PEFT con auditoría PQC (FIPS 203/204) | no disponible en la informacion proporcionada | Mismo toolkit, dominio de criptografía post-cuántica |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- No es un sandbox de ejecución: el autor lo describe explícitamente como control compensatorio. Hay que mantener enforcement determinista (registros privados, lockfiles, IAM, sandboxes y gates de CI).
- Diseñado para spans de tokens cortos y deterministas (comandos CLI, SDK, configuración), no para prosa abierta de varios párrafos.
- Idioma declarado únicamente inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación heredado del modelo base Qwen2.5-1.5B-Instruct, un modelo pequeño con conocimiento factual limitado.
- Las ediciones son específicas de las dos reglas npm compiladas; no convierten al modelo en un asistente de seguridad general.
- El adaptador depende de la revisión exacta del modelo base (989aa7980e4cf806f80c7fef2b1adb7bc71aa306); otras revisiones pueden alterar el comportamiento esperado.
- Uso comercial permitido por la licencia Apache 2.0, pero la responsabilidad sobre las recomendaciones generadas recae en el integrador.
- Repositorio con muy poca tracción (45 descargas, 1 like) y fecha de creación futura respecto a la redacción; conviene validar la reproducibilidad antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pallakatos/Qwen2.5-1.5B-Instruct-neurogit-gfn-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio GitHub: https://github.com/pallakatos/neurogit-gfn
- Demo interactiva (HF Space): https://huggingface.co/spaces/p4lcsi/neurogit-gfn
- Paquete PyPI: https://pypi.org/project/neurogit-gfn/
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24727941
- DOI de software: https://doi.org/10.5281/zenodo.24727308
- Benchmarks: https://github.com/pallakatos/neurogit-gfn/blob/main/docs/BENCHMARKS.md
- Ensayo de contexto: https://pallakatos.substack.com/p/lift-the-quarantine-not-the-controls
- Auditoría PQC (12 modelos): https://pallakatos.github.io/neurogit-gfn/demo/pqc.html
- Adaptador PQC relacionado: https://huggingface.co/pallakatos/Qwen2.5-Coder-7B-Instruct-neurogit-gfn-pqc
