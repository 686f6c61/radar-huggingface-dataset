# pallakatos/Qwen2.5-Coder-7B-Instruct-neurogit-gfn-pqc

## Resumen

Qwen2.5-Coder-7B-Instruct-neurogit-gfn-pqc es un adaptador LoRA PEFT publicado por el usuario pallakatos sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. No se trata de un modelo entrenado de forma convencional: el autor lo describe como un "parche virtual" compilado en forma cerrada (cero pasos de entrenamiento) mediante su herramienta NeuroGit-GFN v1.0.7, que aplica ediciones de conocimiento sobre los pesos a partir de un paquete de políticas declarativo llamado nist_pqc_migration.yaml. El objetivo es inyectar en el modelo conocimiento operativo sobre criptografía post-cuántica (PQC) según los estándares FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA).

El adaptador modifica el comportamiento del modelo en tres reglas concretas: generación de claves TLS con ML-DSA-65, negociación de grupo TLS 1.3 híbrido X25519MLKEM768 y configuración de KexAlgorithms en OpenSSH con mlkem768x25519-sha256. El autor reporta que, tras la compilación, el modelo pasa 9 de 12 comprobaciones en vivo contra OpenSSL 3.6.2 y OpenSSH 10.5p1, frente a 0 de 12 con los pesos base sin editar.

Es relevante ahora porque la migración a criptografía post-cuántica es un requisito creciente en infraestructura crítica y el enfoque de edición de conocimiento sobre un modelo de código existente evita un reentrenamiento completo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es de 0.0 GB, lo que sugiere que los pesos del adaptador podrían no estar efectivamente subidos o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-7B-Instruct, no confirmada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bfloat16 safetensors; el base admite las cuantizaciones habituales de Qwen2.5, no confirmadas aqui) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros. La innovación del artefacto no está en la arquitectura del modelo base, sino en el método de edición: NeuroGit-GFN compila un paquete de políticas (tres reglas en nist_pqc_migration.yaml) en un adaptador LoRA en forma cerrada, sin pasos de entrenamiento (0 training steps). Es decir, los pesos del adaptador se calculan analíticamente a partir de las reglas y del modelo base, no mediante descenso de gradiente sobre un corpus.

El autor reporta el resultado de la verificación gfn compile --verify: 17 de 19 comprobaciones pre-flight superadas, 9 de 12 comprobaciones en vivo contra OpenSSL 3.6.2 y OpenSSH 10.5p1 (frente a 0 de 12 en los pesos base sin editar), 3 de 3 exenciones de hardware/middlebox respetadas y 6 de 6 tests unitarios de código preservados. También indica un tiempo de rollback de una sola regla de 9,4 a 11,2 ms en CPU. No se proporcionan datos sobre el corpus de entrenamiento porque no hay entrenamiento; la "supervisión" proviene de las reglas declarativas y de las comprobaciones en vivo.

## Capacidades

- Generación de código y texto heredada del base Qwen2.5-Coder-7B-Instruct (no verificada de forma independiente en la información disponible).
- Generación de configuraciones de criptografía post-cuántica: claves ML-DSA-65 con OpenSSL, grupos TLS 1.3 híbridos X25519MLKEM768 y KexAlgorithms de OpenSSH con mlkem768x25519-sha256.
- Aplicación de exenciones de compatibilidad declaradas: FIPS-140-2 HSM heredado, middlebox TLS heredado y límite de tamaño de paquete en SSH heredado.
- Preservación de tests unitarios de código (6 de 6 según el autor).
- Rollback selectivo de reglas individuales mediante la herramienta gfn revert (tiempo reportado inferior a 12 ms en CPU).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Migración asistida de configuración TLS en servidores: el modelo puede generar el comando openssl genpkey -algorithm ML-DSA-65 para la clave privada del servidor, sustituyendo la generación RSA/ECDSA por defecto, lo que encaja en runbooks de hardening.
- Endurecimiento de OpenSSH en flotas: el adaptador produce bloques KexAlgorithms con mlkem768x25519-sha256 y curve25519-sha256, útil para generar plantillas de sshd_config en despliegues masivos.
- Revisión de configuraciones TLS 1.3 en pipelines de CI: dado que el modelo conoce el grupo híbrido X25519MLKEM768, puede emplearse para validar o proponer cambios en configuraciones de terminadores TLS y detectar grupos no post-cuánticos.
- Generación de documentación de cumplimiento: el modelo puede redactar notas de migración que citen FIPS 203 y FIPS 204 y expliquen las exenciones aplicadas, apoyándose en las reglas compiladas.
- Asistencia en auditorías de criptografía: al incorporar las exenciones de middlebox y HSM heredado, el modelo puede señalar cuándo una configuración heredada sigue siendo aceptable y cuándo debe migrarse.
- Formación interna de equipos de seguridad: el adaptador sirve como base para un asistente que explique la diferencia entre ML-KEM y ML-DSA y muestre comandos concretos, sin necesidad de desplegar un modelo especializado desde cero.
- Reversión controlada en producción: gracias a gfn revert, un equipo puede generar variantes del adaptador con una o varias reglas desactivadas para comparar comportamientos antes de aplicar el cambio en infraestructura real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de verificación del compilador de reglas, que se recogen a continuación:

| Metrica | Resultado reportado |
|---|---|
| Comprobaciones pre-flight (gfn compile --verify) | 17/19 superadas |
| Comprobaciones en vivo OpenSSL 3.6.2 y OpenSSH 10.5p1 | 9/12 con adaptador; 0/12 con pesos base |
| Exenciones de hardware/middlebox respetadas | 3/3 |
| Tests unitarios de código preservados | 6/6 |
| Tiempo de rollback de una regla (CPU) | 9,4–11,2 ms |

No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador sobre un modelo de 7B, los requisitos son los del base Qwen2.5-Coder-7B-Instruct más el pequeño overhead del adaptador LoRA.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base, cabría esperar GPUs de 16-24 GB en bfloat16, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: el autor indica carga mediante PEFT (PeftModel.from_pretrained) y menciona vLLM como opción, además de la herramienta neurogit-gfn para reproducir o revertir reglas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-neurogit-gfn-pqc | 7B (base) + adaptador LoRA | No disponible | Edición de conocimiento PQC sobre base de código | apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en esta ficha | Modelo de código generalista | apache-2.0 | Hugging Face (ampliamente usado) |
| Alternativas de edición de conocimiento sobre LLM | No disponible | No disponible | Métodos como ROME, MEMIT o adaptadores LoRA supervisados | Variable | No disponible |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio reporta 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que genera dudas razonables sobre si los pesos del adaptador están realmente publicados y son utilizables.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el base Qwen2.5-Coder-7B-Instruct y aplicar el adaptador con PEFT.
- El alcance es muy estrecho: solo tres reglas de migración PQC; no debe esperarse mejora general en código, razonamiento o matemáticas.
- Las métricas de verificación (9/12 en vivo, 17/19 pre-flight) las aporta el propio autor y no han sido replicadas de forma independiente.
- El método de compilación en forma cerrada sin entrenamiento no cuenta con validación por pares en la información disponible; el riesgo de que las reglas se apliquen de forma incompleta o errónea en contextos distintos a los probados no está cuantificado.
- Riesgo de alucinación en detalles criptográficos: aunque el adaptador inyecte comandos concretos, el modelo podría mezclar parámetros de ML-KEM y ML-DSA o proponer combinaciones no válidas fuera de las tres reglas compiladas.
- Idiomas soportados no declarados; la model card está en inglés y no se confirma comportamiento en castellano.
- Las exenciones de compatibilidad (HSM FIPS-140-2, middlebox TLS y SSH) pueden quedar obsoletas si el entorno objetivo cambia; el adaptador no las reevalúa dinámicamente.
- Licencia apache-2.0 declarada, pero conviene verificar la licencia del modelo base y de la herramienta neurogit-gfn antes de uso comercial en producción.
- No hay información sobre sesgos, evaluación de seguridad ni robustez frente a prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/pallakatos/Qwen2.5-Coder-7B-Instruct-neurogit-gfn-pqc
- Repositorio GitHub de NeuroGit-GFN: https://github.com/pallakatos/neurogit-gfn
- Paquete PyPI neurogit-gfn 1.0.7: https://pypi.org/project/neurogit-gfn/1.0.7/
- Demo interactiva PQC y auditoría de 12 modelos: https://pallakatos.github.io/neurogit-gfn/demo/pqc.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
