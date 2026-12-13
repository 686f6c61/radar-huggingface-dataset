# Snapkitty/bf-jwt-policy

## Resumen

BF-JWT-Policy es un componente de software publicado en Hugging Face por el autor Snapkitty (autoria declarada de Ahmad Ali Parr y Jessica L. Williams, SNAPKITTYWEST). No es un modelo de lenguaje ni una red neuronal: es una libreria de evaluacion de politicas de autorizacion para tokens JWT, escrita en Ada con verificacion formal SPARK y expuesta a Rust mediante FFI. El repositorio empaqueta una maquina virtual de Brainfuck verificada formalmente que se utiliza como motor de evaluacion de politicas, no como primitiva criptografica.

El proyecto nace como respuesta a un diseno anterior denominado BF256, en el que el propio autor reconoce haber usado Brainfuck como primitiva criptografica y haberlo roto mediante algebra lineal en tiempo O(n³), aprovechando que las operaciones de suma y resta de Brainfuck son transformaciones afines sobre Z/256Z. La version actual separa responsabilidades: la firma del JWT se realiza con algoritmos estandar (HS256 o ES256) y el programa Brainfuck solo decide si una peticion queda autorizada.

Su relevancia es de nicho y muy especifica: resulta interesante para equipos que trabajan en sistemas de control de acceso con requisitos de verificacion formal, ya que la model card declara que GNATprove demuestra el 100 % de los chequeos (desbordamientos, indices, terminacion y no interferencia). No debe confundirse con un modelo generativo y no ofrece ninguna capacidad de inferencia de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Maquina virtual de Brainfuck verificada en SPARK/Ada, expuesta a Rust por FFI; evaluacion de politicas sobre JWT |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (AGPL-3.0, BSL 1.1 con transicion a MIT, MIT) |
| Formato de pesos | no disponible (codigo fuente Ada y Rust; no hay pesos) |

## Arquitectura y entrenamiento

La arquitectura consta de tres capas. La primera es la firma del JWT con HS256 o ES256, algoritmos estandar y seguros. La segunda es una maquina virtual de Brainfuck escrita en Ada y verificada con SPARK, cuyo programa Brainfuck codifica la politica de autorizacion. La tercera es una capa de enlace Rust que compila el codigo Ada y expone la funcionalidad mediante FFI. El secreto criptografico es la clave HMAC, no la cinta inicial de la maquina virtual, que era el error de diseno de BF256.

No existe entrenamiento ni ajuste de pesos: el proyecto no emplea datos, no usa RLHF ni DPO y no incorpora tecnicas de decodificacion. La innovacion tecnica es la verificacion formal: segun la model card, GNATprove a nivel 2 demuestra el 100 % de los chequeos, con cero comprobaciones fallidas y cero no demostradas, cubriendo desbordamientos, indices, terminacion mediante invariante de contador de pasos decreciente, determinismo y no interferencia de entradas secretas hacia salidas publicas.

## Capacidades

- Evaluacion de politicas de autorizacion expresadas como programas Brainfuck sobre peticiones JWT.
- Verificacion de firmas JWT estandar mediante HS256 y ES256.
- Garantias formales de seguridad de memoria, ausencia de desbordamientos de buffer y terminacion.
- Determinismo: misma entrada produce siempre la misma salida, demostrado formalmente.
- No interferencia: las entradas secretas no se filtran a las salidas publicas, demostrado formalmente.
- Integracion con Rust mediante FFI y compilacion del codigo Ada desde Cargo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Control de acceso en APIs: el modelo se usaria como motor que evalua la politica codificada en Brainfuck contra los claims del JWT, devolviendo un contexto de politica (por ejemplo, rol de administrador) o una denegacion explicita.
- Sistemas con requisitos de certificacion formal: en entornos donde se exige demostrar terminacion y ausencia de fugas de informacion, las pruebas de GNATprove aportan evidencia reutilizable en auditorias.
- Pasarelas de autorizacion de baja latencia: al tratarse de una maquina virtual con contador de pasos acotado, el coste de evaluacion es predecible y determinista, adecuado para proxies y sidecars.
- Politicas de autorizacion versionadas como codigo: la politica vive en un programa Brainfuck revisable y auditable, lo que permite tratar los cambios de permisos como cambios de codigo sujetos a revision.
- Entornos de investigacion en verificacion formal: el repositorio sirve como ejemplo didactico de como verificar una maquina virtual Turing-completa con SPARK y conectarla a Rust.
- Migracion desde disenos criptograficos propios: equipos que hayan implementado esquemas caseros pueden usar el proyecto como referencia de separacion entre firma estandar y logica de politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el resultado de GNATprove (100 % demostrado, 0 comprobaciones fallidas, 0 no demostradas) y la complejidad teorica del ataque a BF256 (O(n³), con n tipicamente inferior a 100 celdas).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal y no requiere GPU.
- GPU recomendadas: ninguna.
- Cabe en cualquier CPU que ejecute un binario Rust compilado con el codigo Ada enlazado.
- Opciones de despliegue: compilacion con Cargo (`cargo build --release`) y ejecucion del ejemplo `jwt_policy_demo`; verificacion previa con `gnatprove -P bf_vm.gpr --level=2 --report=all`.
- Latencia y throughput: no disponibles; dependen del tamano de la cinta y del numero de pasos de la politica.

## Comparativa con modelos similares

| Proyecto | Tipo | Verificacion formal | Licencia | Disponibilidad |
|---|---|---|---|---|
| BF-JWT-Policy | VM Brainfuck en SPARK para politicas JWT | GNATprove, 100 % demostrado (segun model card) | Tri-licencia AGPL-3.0 / BSL 1.1 / MIT | Hugging Face y GitHub |
| Bibliotecas JWT estandar (por ejemplo, jsonwebtoken en Rust) | Verificacion de firmas y claims | No | MIT o Apache-2.0 | Amplia |
| Motores de politicas (por ejemplo, OPA/Rego) | Evaluacion de politicas declarativas | No | Apache-2.0 | Amplia |
| Modelos de lenguaje para clasificacion de acceso | Inferencia neuronal | No | Variable | Amplia |

La comparativa con modelos de lenguaje no procede: BF-JWT-Policy no compite en la categoria de modelos generativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni admite prompts; cualquier expectativa de inferencia es incorrecta.
- El proyecto es de creacion muy reciente (septiembre de 2026) y no registra descargas ni likes, por lo que carece de validacion independiente.
- Las afirmaciones de verificacion formal provienen de la model card del autor y no se han reproducido de forma independiente; conviene ejecutar GNATprove antes de confiar en ellas.
- La licencia AGPL-3.0 impone obligaciones de comparticion de codigo, incluido el uso en red; el uso comercial propietario requiere una licencia comercial de pago de Snapkitty Collective LLC.
- La licencia BSL 1.1 con transicion a MIT introduce condiciones temporales que deben revisarse antes de produccion.
- El uso de Brainfuck como lenguaje de politicas complica la legibilidad, el mantenimiento y la revision por parte de equipos no especializados.
- La model card incluye mensajes promocionales y referencias a un ataque propio a BF256; no hay publicacion academica revisada por pares citada.
- Riesgo de alucinacion y sesgos: no aplica al no ser un modelo estadistico.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/bf-jwt-policy
- Repositorio en GitHub: https://github.com/SNAPKITTYWEST/bf-jwt-policy
- Licencia: https://huggingface.co/Snapkitty/bf-jwt-policy/blob/main/LICENSE
- Contacto para licencia comercial: A.parr@belespritdaccord.uk
