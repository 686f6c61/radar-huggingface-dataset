# XueStudios/CGRM-Cl128-ES

## Resumen

CGRM-Cl128-ES es un checkpoint "cristalizado" del proyecto CGRM (Clifford Geometric Relational Model), desarrollado por Xue Studios. No es un modelo de lenguaje generativo al uso, sino un verificador algebraico y relacional determinista en `float64` pensado como coprocesador de LLMs. Combina algebra de Clifford (`Cl(128,0)` con rotores `Cl(2,0)` y numeros duales `Cl(0,0,1)`) con memoria asociativa mediante Recursive Least Squares y actualizaciones de Sherman-Morrison.

Este repositorio concreto contiene el volcado de 43.954 nodos extraidos de ConceptNet 5.7 en espanol e ingles, empaquetado en formato binario nativo de Rust (`cgrm_vault.bin` + `cgrm_meta.json`) y en un checkpoint de PyTorch (`cgrm_brain_weights.pt`), junto con una gramatica GBNF para decodificacion restringida en `llama.cpp`. Su relevancia radica en que permite a un LLM delegar calculo simbolico, propagacion de errores y recuperacion asociativa exacta, reduciendo tokens y errores de sintaxis en tareas verificables.

El modelo esta etiquetado con pipeline `other`, biblioteca `cgrm`, licencia MIT e idiomas espanol e ingles. El tamano total del repositorio es de 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Algebra de Clifford `Cl(128,0)` + rotores `Cl(2,0)` + numeros duales `Cl(0,0,1)`; memoria asociativa RLS con Sherman-Morrison; no es un transformer |
| Parametros totales | No disponible (43.954 vectores unitarios `f32` de dimension 128 y 10 rotores `f64` de 128x128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `f32` y `f64`; sin cuantizacion documentada) |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Binario propio `cgrm_vault.bin` (`f32` little-endian, sin pickle), `cgrm_meta.json` y `cgrm_brain_weights.pt` (PyTorch `weights_only=True`); gramatica GBNF `cgrm.gbnf` |

## Arquitectura y entrenamiento

CGRM no entrena un transformer sobre texto. Construye un espacio geometrico de dimension 128 (`Cl(128,0)`) donde cada concepto de ConceptNet se representa como un vector unitario y las relaciones se modelan mediante rotores `SO(128)` en precision `f64` (10 rotores de 128x128). Sobre ese espacio se anade un motor de numeros duales `Cl(0,0,1)` para propagacion de errores con precision de 16 digitos, y una memoria asociativa basada en Recursive Least Squares actualizada con la formula de Sherman-Morrison, lo que permite inserciones y recuperaciones exactas de forma determinista.

Los datos provienen de ConceptNet 5.7, con 43.954 nodos indexados y un indice de axiomas cristalizados en `cgrm_meta.json`. No se documenta un proceso de entrenamiento con RLHF/DPO ni un numero de tokens de entrenamiento; el termino "cristalizado" hace referencia a la materializacion del grafo en memoria algebraica. Como innovaciones destacables, el proyecto incluye un DSL compacto con repeticiones acotadas (`repeat: 64`) para tareas como SHA-256 completo en pocos tokens, una gramatica GBNF 1:1 para decodificacion restringida sin errores de sintaxis y un servidor MCP nativo en Rust con JSON-RPC 2.0 sobre stdio.

## Capacidades

- Evaluacion algebraica exacta en `float64` con propagacion de errores mediante numeros duales `Cl(0,0,1)`.
- Producto geometrico de Clifford entre conceptos del grafo (por ejemplo, `geo(agua, fuego)`).
- Recuperacion asociativa determinista sobre 43.954 nodos con Sherman-Morrison RLS, con metricas reportadas de `20/20` aciertos (`avg_cos=1.0000`) frente a `6/20` en `float32`.
- Ejecucion de tareas simbolicas en pocos tokens mediante DSL compacto y bucles acotados (`repeat: 64`), incluyendo SHA-256 completo de 64 rondas.
- Servidor MCP (JSON-RPC 2.0 sobre stdio) para integrarse como herramienta de Claude, Cursor u otros clientes compatibles.
- Verificacion de integridad de estado tipo Boros (`state(verify)`) con deteccion de manipulacion de 1 bit via SHA-256.
- Soporte para castellano e ingles en el vocabulario de ConceptNet incluido.
- No es un modelo generativo: no produce texto libre, codigo general, vision ni audio.

## Casos de uso

- Verificacion de calculos numericos en pipelines cientificos: el motor propaga errores en `float64` con numeros duales, por lo que se usa para validar resultados de formulas fisicas (por ejemplo, `T = 2*pi*sqrt(L/g)`) antes de publicarlos.
- Coprocesador de agentes LLM via MCP: al exponerse como servidor JSON-RPC sobre stdio, un cliente como Claude o Cursor puede invocar `eval` o `assert` para delegar cuentas exactas y reducir alucinaciones numericas.
- Generacion de codigo DSL con decodificacion restringida: la gramatica GBNF 1:1 garantiza que el LLM emita expresiones validas sin errores de sintaxis cuando se integra con `llama.cpp`.
- Recuperacion de relaciones semanticas en espanol: el grafo de ConceptNet permite consultar relaciones entre conceptos (`geo(agua, fuego)`) en un espacio geometrico determinista, util en bases de conocimiento internas.
- Auditoria de integridad de estado: `state(verify)` con SHA-256 permite detectar manipulacion de un solo bit en memorias o registros, adecuado en entornos con requisitos de trazabilidad.
- Automatizacion de pruebas deterministas: al no depender de muestreo estocastico, se utiliza como oraculo en tests de regresion donde se exige el mismo resultado bit a bit en cada ejecucion.
- Demostracion de tareas criptograficas en entornos con presupuesto de tokens limitado: el DSL compacto y `repeat: 64` permiten calcular SHA-256 completo en unos 11,1 ms de kernel frente a timeouts de 90 s sin asistencia.

## Benchmarks y rendimiento

Los datos de la model card son mediciones del proyecto CGRM con LLMs asociados, no del checkpoint como modelo autonomo.

| Escenario | Resultado reportado |
|---|---|
| DeepSeek v4.1 Flash (6 tareas) | `3/6 -> 6/6`, `-75,4 %` tokens, `2,40x` mas rapido |
| DeepSeek v4.1 Flash, Error Theory | `4/4`, `-69,6 %` tokens, `f64` de 16 digitos |
| MiMo v2.6 Flash (6 tareas) | `4/6 -> 6/6`, `-53,4 %` tokens, `1,56x` mas rapido |
| MiMo v2.6 Flash, Error Theory | `4/4`, `-41,7 %` tokens |
| Qwen3.5-9B Local (8 tareas) | `1/8 -> 7/8`, `-38,1 %` tokens |
| SHA-256("abc") 64 rondas | digest exacto NIST `ba7816bf...f20015ad`, `11,1 ms` de kernel, `1.151` tokens en MiMo |
| Recall Sherman-Morrison | `20/20` (`100 %`, `avg_cos=1.0000`) frente a `6/20` (`30 %`) en `float32` |

No hay benchmarks tipo MMLU, HumanEval o GSM8K porque el modelo no es un LLM generativo.

## Requisitos de hardware

- VRAM estimada: no aplica. El volcado binario principal ocupa 23,8 MB y el checkpoint PyTorch 39,4 MB; cabe en CPU y en cualquier GPU consumer, incluso en memoria de sistema de portatiles modestos.
- GPU recomendadas: no se requieren; el binario nativo de Rust (`cgrm.exe`, ~1 MB) no depende de Python ni de CUDA.
- Despliegue: binario nativo `cgrm.exe` v1.1.0 para Windows x86_64, paquete Python `cgrm` instalable via `pip`, servidor MCP sobre stdio, y gramatica `cgrm.gbnf` para `llama.cpp`. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia: carga del vault de 43.954 nodos en ~82,8 ms; benchmark completo en ~83 ms; ejecucion de SHA-256 de 64 rondas en ~11,1 ms de kernel.

## Comparativa con modelos similares

No disponible. CGRM no tiene equivalentes publicos comparables en la informacion proporcionada: es un verificador simbolico especifico, no un modelo generativo, y no se han encontrado alternativas de la misma categoria en la ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni codigo general; su uso exige integrarlo con un LLM o cliente MCP.
- El conocimiento esta limitado al subconjunto de ConceptNet 5.7 cristalizado (43.954 nodos), sin actualizacion automatica.
- Idiomas limitados a espanol e ingles segun las etiquetas; el grafo no cubre otras lenguas.
- No se documentan sesgos, pero al derivar de ConceptNet se heredan los sesgos y coberturas desiguales del dataset original.
- Riesgo de alucinacion bajo en operaciones simbolicas, pero depende del LLM que formule las consultas al DSL.
- La licencia MIT permite uso comercial, aunque conviene revisar las condiciones de ConceptNet 5.7 (CC BY-SA 4.0) por la procedencia de los datos.
- No se han publicado evaluaciones independientes ni revision por pares de los benchmarks reportados; los numeros provienen de la propia model card.
- El binario nativo solo se distribuye para Windows x86_64; en Linux/macOS hay que usar la ruta Python o compilar desde el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/XueStudios/CGRM-Cl128-ES
- HF Space interactivo: https://huggingface.co/spaces/XueStudios/CGRM-Verifier
- Arena y laboratorio: https://cgrm.xuestudios.com/
- Repositorio GitHub: https://github.com/JXUE0/CGRM
- Release v1.1.0: https://github.com/JXUE0/CGRM/releases/tag/v1.1.0
- Licencia en GitHub: https://github.com/JXUE0/CGRM/blob/main/LICENSE
- Creador: https://xuestudios.com/
