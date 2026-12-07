# shivanshDIMRI/code-security-auditor-qwen

## Resumen

Code Security Auditor v2 es un adaptador LoRA sobre el modelo base Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario shivanshDIMRI. Su proposito es especializar un modelo de codigo pequeno en la auditoria de seguridad de codigo fuente: detectar vulnerabilidades, clasificarlas con identificadores CWE de MITRE y severidades CVSS, explicar el vector de explotacion y proponer un parche corregido listo para produccion. El entrenamiento se ha realizado sobre 4.568 trazas ChatML multilingues que cubren Rust, Java, Ruby, PHP, Python, C/C++, Go, JavaScript/TypeScript y Solidity.

La relevancia de este adaptador radica en su enfoque: en lugar de un modelo generalista de gran tamano, se opta por un LoRA de rango 16 sobre un base de 1.500 millones de parametros, lo que permite ejecutar auditorias de seguridad en hardware de consumo y desplegar el modelo en pipelines de CI/CD o como bot de pre-commit. El autor incluye un workflow de GitHub Actions y hooks de pre-commit en el repositorio asociado, ademas de un notebook de demostracion en Colab.

El modelo se distribuye unicamente como pesos de adaptador PEFT en safetensors (0,4 GB de repositorio), con licencia Apache 2.0 heredada del modelo base. La model card esta redactada en ingles y el unico idioma declarado es el ingles, aunque el modelo base Qwen2.5-Coder tiene cobertura multilingue mas amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-Coder-1.5B-Instruct soporta 32.768 tokens, segun el modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se publica en bfloat16 y puede combinarse con cuantizaciones del base (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (declarado); el base tiene cobertura multilingue adicional |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors, GGUF u otro formato compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) de rango 16 y alpha 32 aplicado sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del transformer Qwen2.5-Coder-1.5B-Instruct. El entrenamiento se realizo en precision bfloat16 sobre una NVIDIA GeForce RTX 5070 (arquitectura Blackwell, sm_120) con PyTorch 2.11 y CUDA 12.8. No se especifica el numero de pasos, la tasa de aprendizaje ni el numero de epocas.

El dataset de entrenamiento consta de 4.568 trazas ChatML de auditoria de seguridad, con 240 registros de holdout estratificado para evaluacion. La composicion por lenguaje incluye mas de 1.100 ejemplos para cada uno de Rust, Java, Ruby y PHP, ademas de ejemplos de Python, C/C++, Go, JavaScript/TypeScript y Solidity. Las categorias de vulnerabilidad cubiertas incluyen desbordamientos de buffer (CWE-787, CWE-119), doble free y use-after-free (CWE-415, CWE-416), condiciones de carrera (CWE-362), desbordamiento de enteros (CWE-190), inyeccion JNDI/Log4Shell (CWE-917, CVE-2021-44228), deserializacion insegura (CWE-502), inyeccion SQL (CWE-89), path traversal (CWE-22), inyeccion de comandos (CWE-78), XSS (CWE-79), mass assignment (CWE-915), file inclusion (CWE-98) y type juggling en PHP (CWE-697). Aproximadamente un 15% de los ejemplos son fragmentos ya securizados como controles negativos para calibrar falsos positivos.

No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el ajuste es exclusivamente supervisado sobre trazas de auditoria.

## Capacidades

- Deteccion de vulnerabilidades en codigo fuente en Rust, Java, Ruby, PHP, Python, C/C++, Go, JavaScript/TypeScript y Solidity.
- Clasificacion con identificadores CWE de MITRE y asignacion de severidad CVSS.
- Explicacion del vector de explotacion del adversario para cada hallazgo.
- Generacion de parches corregidos listos para produccion.
- Calibracion de falsos positivos mediante ejemplos negativos ya securizados.
- Formato conversacional ChatML con rol de sistema para definir el rol de auditor.
- Integracion en CI/CD mediante GitHub Actions y hooks de pre-commit proporcionados por el autor.
- Capacidades heredadas del base Qwen2.5-Coder-1.5B-Instruct: generacion de codigo, razonamiento sobre codigo y soporte de tool calling (no verificado especificamente en el adaptador).
- Capacidades multilingues limitadas al ingles declarado; el base soporta mas idiomas.

## Casos de uso

- Auditoria automatizada en CI/CD: el workflow de GitHub Actions incluido en el repositorio permite analizar cada pull request y bloquear fusiones cuando se detectan CWE de severidad alta. El modelo cabe en una GPU de consumo, por lo que puede ejecutarse en runners autoalojados.
- Bot de pre-commit: mediante los hooks `.pre-commit-hooks.yaml`, el modelo revisa los ficheros modificados antes de confirmar el commit, detectando patrones como `unsafe` en Rust o `unserialize()` en PHP.
- Revision de codigo legacy en Java: el adaptador cubre mas de 1.100 ejemplos de Java centrados en JNDI/Log4Shell, deserializacion con `ObjectInputStream` y SpEL, lo que lo hace util para auditar aplicaciones empresariales antiguas.
- Analisis de seguridad en Rust para sistemas embebidos: detecta desreferencias de punteros crudos, doble free con `Box::from_raw`, `Vec::set_len` sin inicializar y `unsafe impl Send/Sync` no seguro.
- Auditoria de aplicaciones web en PHP y Ruby: identifica inyeccion SQL en `mysqli_query` y ActiveRecord, LFI/RFI, object injection via `unserialize()` y `YAML.load`, y XSS en ERB con `html_safe`.
- Formacion y concienciacion en seguridad: el modelo explica el vector de explotacion paso a paso, lo que permite generar material didactico o revisiones guiadas para equipos junior.
- Triaje de hallazgos de escaneres estaticos: dado un fragmento marcado por una herramienta SAST, el modelo puede confirmar o descartar el falso positivo y proponer el parche concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 240 trazas de holdout estratificado, pero no reporta metricas de precision, recall, F1 ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1.500 millones de parametros en bfloat16 requiere aproximadamente 3 GB; con cuantizacion de 4 bits, alrededor de 1 GB. El adaptador LoRA anade unos 0,4 GB.
- GPU recomendadas: el autor entreno en una RTX 5070 (Blackwell, sm_120); cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes con 8 GB o mas.
- Opciones de despliegue: transformers con PEFT, vLLM (fusionando el adaptador), llama.cpp u Ollama (requiere convertir el adaptador a GGUF y fusionarlo con el base), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-security-auditor-qwen (este) | 1,5B + LoRA r=16 | no disponible | Auditoria de seguridad multilingue CVE/CWE | apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens | Generacion de codigo general | apache-2.0 | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Generacion de codigo general | Llama 2 custom | Hugging Face |
| StarCoder2-3B | 3B | 16.384 tokens | Generacion de codigo general | BigCode OpenRAIL-M | Hugging Face |

La comparativa es aproximada: no existen benchmarks publicados del adaptador frente a estos modelos en tareas de auditoria de seguridad. La ventaja principal del adaptador es su especializacion y su bajo coste de despliegue; su desventaja es que no supera en conocimiento general a modelos de mayor tamano.

## Limitaciones y advertencias

- Modelo de 1.500 millones de parametros: su capacidad de razonamiento sobre codigo complejo es inferior a la de modelos de 7B o superiores, lo que puede aumentar los falsos negativos en vulnerabilidades sutiles.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: puede inventar identificadores CWE, CVSS o parches que no compilan; toda salida debe validarse con pruebas y revision manual.
- El dataset es relativamente pequeno (4.568 trazas) y esta sesgado hacia Rust, Java, Ruby y PHP; la cobertura de Python, C/C++, Go, JavaScript/TypeScript y Solidity es menor.
- No sustituye a un analisis SAST/DAST profesional ni a una revision humana; debe usarse como capa complementaria.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del base Qwen2.5-Coder; conviene revisar la licencia del base por si hubiera restricciones adicionales.
- No se han publicado evaluaciones independientes ni benchmarks; el rendimiento real en produccion es desconocido.
- El repositorio tiene muy pocas descargas (65) y cero likes, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivanshDIMRI/code-security-auditor-qwen
- Repositorio GitHub: https://github.com/shiv677/code-security-auditor
- Demo en Colab: https://colab.research.google.com/github/shiv677/code-security-auditor/blob/main/demo.ipynb
- Workflow de CI/CD: https://github.com/shiv677/code-security-auditor/actions/workflows/security-audit.yml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
