# pallakatos/Qwen2.5-1.5B-Instruct-neurogit-gfn-demo

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA PEFT de 575 KB construido sobre `Qwen/Qwen2.5-1.5B-Instruct` (revision `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`). Lo desarrolla el usuario pallakatos como demostracion de NeuroGit-GFN (`gfn` 1.0.6), una herramienta de edicion de conocimiento que compila modificaciones de pesos en forma cerrada, sin pasos de optimizador ni descenso de gradiente. El adaptador tiene rango 7, se aplica sobre `down_proj` de las capas 20, 22, 23 y 26, y se acompana de un libro de reversiones offline (`gfn_ledger.npz`, 1,4 MB) que permite retirar reglas individuales en CPU en menos de un milisegundo.

El objetivo es demostrar una tecnica de parcheo de comportamiento determinista sobre un LLM pequeno: en lugar de reentrenar, se inyectan reglas concretas (por ejemplo, sustituir `axios` por `got` o anadir un registro npm corporativo) que se activan en las respuestas del modelo. Es relevante ahora porque plantea un mecanismo de control de politicas a nivel de modelo que podria integrarse como capa compensatoria en pipelines de seguridad, aunque el propio autor advierte que no sustituye a controles deterministas como lockfiles, IAM o sandboxes.

La ficha describe el adaptador tal y como se publica: una demo de compilacion compositional de dos reglas simultaneas (`inc-2026-0331-npm-axios-to-got` y `plat-104-npm-registry-policy`) con capacidad de revertir selectivamente la primera de ellas. El modelo base subyacente es un transformer decoder-only de 1.5B parametros con contexto de 32K, pero las capacidades efectivas de este artefacto estan limitadas a los spans de tokens estructurados que el autor disena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | 575 KB de adaptador (rango 7); modelo base 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base (heredado) |
| Tipos de cuantizacion | no disponible para el adaptador; el base soporta bfloat16, GPTQ, AWQ, GGUF |
| Idiomas soportados | en (declarado); el base soporta multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); `gfn_ledger.npz` y `gfn_manifest.json` auxiliares |
| Capas editadas | `down_proj` en capas 20, 22, 23, 26 |
| Rango LoRA | 7 |
| Dependencia de runtime | ninguna para servir; `neurogit-gfn` solo para revertir reglas |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de PEFT con rango 7 aplicado a las proyecciones `down_proj` de cuatro capas del decoder de Qwen2.5-1.5B-Instruct. La innovacion no esta en la arquitectura del adaptador, sino en el metodo de compilacion: NeuroGit-GFN resuelve las matrices LoRA en forma cerrada mediante un solver KKT, sin ejecutar pasos de optimizador (0 gradient steps). Esto significa que los pesos del adaptador no provienen de entrenamiento supervisado clasico, sino de la resolucion algebraica de un sistema de restricciones que codifica las dos reglas de edicion.

Las reglas compiladas son dos: una retencion temporal (`inc-2026-0331-npm-axios-to-got`) que reemplaza recomendaciones de `npm install axios` por `npm install got` en formulaciones no vistas, y una regla de plataforma permanente (`plat-104-npm-registry-policy`) que anade `--registry https://npm.corp.internal` a comandos `npm install <pkg>` no exentos, dejando intactos comandos como `npm test` o `npm -v`. El ledger `gfn_ledger.npz` almacena el estado algebraico que permite revertir reglas individuales recalculando los pesos retenidos en ~0,68 ms en CPU sin cargar el modelo base ni ejecutar desaprendizaje por gradiente.

## Capacidades

- Generacion de texto sobre el modelo base Qwen2.5-1.5B-Instruct (razonamiento, codigo, matematicas, multilingue), pero el adaptador solo modifica un subconjunto de comportamientos.
- Edicion compositional de dos reglas simultaneas con resolucion determinista de conflictos.
- Reversion selectiva de reglas individuales en CPU en menos de 1 ms sin tocar el modelo base.
- Generalizacion a formulaciones no vistas del prompt (el autor afirma que funciona "across unseen package-free phrasings").
- Guardia de hermanos: comandos no relacionados (`npm test`, `npm -v`) no se alteran.
- Servible con PEFT/Transformers estandar y con vLLM mediante `--enable-lora --max-lora-rank 16`.
- No soporta tool calling, agentes multi-step, vision ni audio de forma nativa en este adaptador; esas capacidades, si existen, son las del modelo base y no se ven afectadas por el LoRA.
- No se documenta modo thinking ni etiquetas think en este adaptador.

## Casos de uso

- Demostracion de edicion de conocimiento sin reentrenamiento: investigadores que quieran reproducir el flujo `gfn compile` -> `gfn revert` sobre un modelo pequeno para validar la tecnica antes de escalar a modelos mayores.
- Politica de registro npm en entornos corporativos: el adaptador fuerza `--registry https://npm.corp.internal` en comandos de instalacion generados por el modelo, como capa compensatoria en asistentes de desarrollo internos (siempre con lockfiles y CI gates adicionales).
- Cuarentena temporal de dependencias: la regla `inc-2026-0331-npm-axios-to-got` modela como retirar una recomendacion de paquete durante una incidencia de seguridad y revertirla despues sin reentrenar.
- Evaluacion de mecanismos de rollback selectivo: equipos de plataforma pueden medir el coste (0,68 ms CPU) y la precision de revertir una sola regla manteniendo las demas activas.
- Investigacion en seguridad de IA: estudio de como un adaptador de 575 KB puede alterar defaults de un modelo sin modificar los pesos base, relevante para auditoria de artefactos PEFT.
- Pruebas de regresion de pipelines de serving: validar que vLLM con `--enable-lora` sirve correctamente adaptadores de rango bajo y que el comportamiento del base se preserva en prompts no cubiertos.
- Formacion y docencia: ejemplo minimo y reproducible de edicion de modelos con ledger de reversiones, adecuado para talleres sobre PEFT y model editing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a `docs/BENCHMARKS.md` del repositorio de GitHub y al preprint de Zenodo para benchmarks cross-model (1B-14B) y divulgacion de modos de fallo, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- El adaptador en si ocupa 575 KB; el modelo base Qwen2.5-1.5B-Instruct en bfloat16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion 4-bit alrededor de 1 GB.
- Cabe en GPU consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, e incluso en GPUs de 4-6 GB con cuantizacion.
- GPU de datacenter recomendadas para serving concurrente: A100, H100, L40S; tambien vale una T4 para pruebas.
- Despliegue: PEFT + Transformers (ejemplo incluido en la model card), vLLM con `--enable-lora --max-lora-rank 16`, y presumiblemente llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF (no documentado).
- La reversion de reglas (`gfn revert`) se ejecuta en CPU y no requiere cargar el modelo base; latencia reportada de ~0,68 ms por reversion.
- No se publican cifras de throughput ni latencia de inferencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (NeuroGit-GFN demo) | 575 KB LoRA sobre 1.5B | 32K (heredado) | Edicion de conocimiento via LoRA | apache-2.0 | Hugging Face, 34 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32K | LLM instruct generalista | apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA convencionales sobre Qwen2.5-1.5B | variable (MB) | 32K | Fine-tuning supervisado | variable | Hugging Face |
| Herramientas de model editing (ROME, MEMIT) | N/A (metodo) | N/A | Edicion de hechos en MLP | codigo abierto | Repos academicos |

La comparativa directa con otros adaptadores es limitada porque este artefacto es una demo de una tecnica concreta (compilacion en forma cerrada con ledger de reversiones) y no un fine-tuning generalista. Frente a ROME/MEMIT, la diferencia clave es la reversion selectiva en CPU y la ausencia de pasos de optimizador, aunque no se dispone de benchmarks publicos que permitan comparar fidelidad de edicion.

## Limitaciones y advertencias

- Es una demo de dos reglas concretas sobre comandos npm; no es un modelo generalista ni un fine-tuning util para produccion fuera de ese dominio.
- El autor advierte explicitamente que es un control compensatorio, no un sandbox de ejecucion: hay que mantener registros privados, lockfiles, IAM, sandboxes y CI gates.
- Disenado para spans de tokens estructurados (CLI, SDK, configuracion), no para prosa abierta de varios parrafos; la generalizacion fuera de ese formato no esta garantizada.
- Solo declara idioma `en`; el comportamiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion heredado del modelo base Qwen2.5-1.5B-Instruct, que es pequeno y puede producir comandos incorrectos en contextos no cubiertos por las reglas.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las ediciones en dominios distintos al demostrado.
- Los benchmarks cross-model y los modos de fallo estan referenciados pero no incluidos en la model card; hay que consultar el repositorio y el preprint para evaluar robustez.
- El adaptador se publica bajo el ID `pallakatos/...` pero los ejemplos de codigo usan `p4lcsi/...`; conviene verificar el identificador correcto antes de integrarlo.
- No se documenta el proceso de fusion con el modelo base ni la conversion a GGUF, por lo que el despliegue en llama.cpp/Ollama requeriria trabajo adicional no cubierto.

## Enlaces

- Hugging Face: https://huggingface.co/pallakatos/Qwen2.5-1.5B-Instruct-neurogit-gfn-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio GitHub: https://github.com/pallakatos/neurogit-gfn
- Benchmarks del proyecto: https://github.com/pallakatos/neurogit-gfn/blob/main/docs/BENCHMARKS.md
- Demo interactiva (HF Space): https://huggingface.co/spaces/p4lcsi/neurogit-gfn
- Paquete PyPI: https://pypi.org/project/neurogit-gfn/
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24727941
- DOI del software: https://doi.org/10.5281/zenodo.24727308
- Ensayo de contexto (Substack): https://pallakatos.substack.com/p/lift-the-quarantine-not-the-controls
