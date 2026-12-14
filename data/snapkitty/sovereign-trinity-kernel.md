# Snapkitty/sovereign-trinity-kernel

## Resumen

Sovereign Trinity Kernel es un repositorio alojado en Hugging Face por el usuario Snapkitty que, segun su model card, no contiene un modelo de lenguaje en el sentido convencional, sino un paquete LaTeX y un conjunto de herramientas de verificacion formal para generar articulos de investigacion criptografica. El sistema combina pruebas en Lean 4 (sin `sorry`), kernels verificados con Dex, un emulador de CPU 6502 que actua como orquestador de un esquema Mixture-of-Agents, entropia de un generador cuantico de numeros aleatorios (ANU QRNG) y renderizado con LuaLaTeX en tiempo de compilacion. Los autores declarados son Ahmad Ali Parr y Jessica L. Williams (SNAPKITTYWEST).

La propuesta central es que cada numero de un paper criptografico se calcule y verifique en lugar de escribirse a mano, de modo que el PDF resultante sea una "especificacion ejecutable". El repositorio se presenta como parte del paquete de envio a NIST `aes-formal`. No se trata, por tanto, de un modelo neuronal con pesos entrenados: no hay parametros, tokenizador, ventana de contexto ni dataset de entrenamiento en la informacion disponible.

Es relevante unicamente como artefacto de investigacion en verificacion formal y reproducibilidad de publicaciones cientificas, no como modelo de IA desplegable. Cualquier evaluacion como modelo de lenguaje carece de sentido con los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; pipeline de verificacion formal (Lean 4 + Dex + emulador 6502 + LuaLaTeX) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (AGPL-3.0, BSL 1.1 con conversion a MIT el 2029-01-01, o MIT, a eleccion) |
| Formato de pesos | no disponible (no hay pesos; artefactos Lean, Dex, Lua y LaTeX) |

## Arquitectura y entrenamiento

El "sistema" descrito en la model card es un pipeline de compilacion con cinco etapas encadenadas: entropia del ANU QRNG (fluctuaciones de vacio medidas en Australia), un emulador de CPU 6502 en Lua que actua como orquestador Mixture-of-Agents, kernels GF(2) verificados con Dex (`libaes_kernels.so`), constantes demostradas en Lean 4 exportadas a `artifacts/qr_constants.json` y computo en tiempo de compilacion con LuaLaTeX. El resultado se sella en una cadena WORM denominada Bifrost.

La logica de enrutamiento MoA se implementa en ensamblador 6502: se carga un byte de entropia en `$2000`, se compara con 128 y se selecciona un agente "aggressive" (95 % de overhead) o "conservative" (115 %). Los artefactos de verificacion incluyen `lean/` (compilacion con `lake build`, cero `sorry`), `dex/aes_kernels.dex`, `lua/lua6502.lua`, `lua/quantum-resources.lua` y `latex/quantum-resources.sty`. No se describe ningun proceso de entrenamiento con datos, RLHF ni DPO, porque no existe tal proceso.

## Capacidades

- Generacion de documentos LaTeX con macros como `\QubitCountTrinity`, `\BicliqueTrinitySeal` y `\TrinityVerifyChain` que calculan valores en tiempo de compilacion.
- Verificacion de aritmetica en Lean 4 mediante `norm_num`, con el objetivo declarado de cero `sorry`.
- Ejecucion de kernels GF(2) con garantias de forma (shape-safe) compilados con Dex.
- Emulacion de un subconjunto de opcodes del 6502 NMOS para orquestacion.
- Consumo de entropia externa via API del ANU QRNG.
- Sellado de artefactos en una cadena WORM.
- No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas fuera del dominio criptografico, vision, audio, tool calling ni soporte multilingue.

## Casos de uso

- Reproducibilidad de papers criptograficos: generar el PDF de un articulo con todos los valores numericos calculados y verificados, de modo que un revisor pueda recompilar y comprobar que las cifras coinciden.
- Auditoria de estimaciones de recursos: usar `\QubitCountTrinity` para derivar recuentos de qubits de un algoritmo (por ejemplo, Shor a 2048 bits) a partir de formulas probadas en Lean 4 en lugar de valores introducidos a mano.
- Docencia de verificacion formal: ilustrar como encadenar pruebas Lean 4 con generacion documental en un caso concreto (kernels GF(2) de AES).
- Integracion en pipelines CI de grupos de investigacion: `./scripts/build.sh` como paso de validacion que falla si alguna prueba Lean deja de cerrar.
- Prototipado de esquemas de entropia externa: evaluar el uso de un QRNG publico como semilla en flujos de compilacion deterministas.
- Referencia para el paquete `aes-formal` de NIST: consultar los artefactos de verificacion asociados a la propuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal.
- CPU: cualquier maquina capaz de ejecutar LuaLaTeX con `--shell-escape`, Lean 4 (`lake build`) y el compilador Dex.
- Dependencias de software: `luasocket`, `lua-cjson` y `libaes_kernels.so` en el directorio de trabajo.
- Conectividad de red: necesaria para consultar el ANU QRNG durante la compilacion.
- GPU: no requerida ni documentada.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es comparable con modelos de lenguaje; sus equivalentes serian herramientas de verificacion formal y generacion documental (por ejemplo, entornos Lean 4 con extraccion a LaTeX), para las que no se aportan datos comparativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene pesos, tokenizador ni contexto. Evaluarlo como IA es un error de categoria.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta; sin evidencia de uso o validacion por terceros.
- La afirmacion de que "el acumulador 6502 ES el estado cuantico" y de que el PDF es un "compromiso criptografico con el estado cuantico del universo" no tiene respaldo cientifico en la informacion disponible; debe tratarse como retorica del autor.
- Dependencia de un servicio externo (ANU QRNG) para la compilacion: introduce no determinismo y un punto de fallo de red.
- La licencia tri-license requiere eleccion explicita; el uso comercial bajo AGPL impone obligaciones de compartir codigo y de uso en red, y existe una licencia comercial propietaria alternativa de pago.
- Fecha de creacion declarada en 2026 y copyright 2026, lo que conviene contrastar con la fecha real de publicacion.
- No hay datos sobre sesgos, alucinacion o cobertura idiomatica porque no hay modelo generativo.
- El contenido de la model card mezcla afirmaciones verificables (Lean 4, Dex, LuaLaTeX) con afirmaciones no verificables; en produccion conviene auditar el codigo del repositorio de GitHub antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-trinity-kernel
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-trinity-kernel
- Licencia: https://huggingface.co/Snapkitty/sovereign-trinity-kernel/blob/main/LICENSE
- Paquete `aes-formal`: https://github.com/SNAPKITTYWEST/aes-formal
- Paper "Sovereign Stack": https://snapkittywest.github.io/hyperkitty/papers/sovereign-stack-unified.pdf
- Contacto comercial: A.parr@belespritdaccord.uk
